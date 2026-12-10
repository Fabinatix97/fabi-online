---
title: 'How to Never Forget a Useful Command Again'
date: '2026-09-30'
status: 'published'
category: 'Essay'
tags:
  - 'bash'
  - 'shell'
  - 'software'
  - 'productivity'
  - 'tools'
  - 'mastery'
coverImage: '/img/blog/fzf-favorites.jpeg'
---

Has this ever happened to you? At some point in the past, you ran into a
specific problem and solved it with a particular shell command. Maybe it took
you a long trial-and-error process to figure that command out. You search your
command history with Ctrl+r, only to find that the command has scrolled too far
back (beyond the history limit), or that you recently reinstalled your system
and all your old commands are gone.

That ends now. In this article, I'll show you how to make sure you never lose a
useful command again.

## Fuzzy finder

Before we begin, I recommend installing a fuzzy finder for the command line. It
makes it much easier to search through your past commands, especially when you
only have a fuzzy recollection of the one you're looking for.

There are plenty of command-line fuzzy finders out there. I use a tool called
`fzf` and highly recommend it. Most Linux distributions include `fzf` in their
package manager (`apt`, `dnf`, and so on). To get it running on Windows or macOS,
or to build it from source, see the [detailed installation
guide](https://github.com/junegunn/fzf#installation).

Once `fzf` is installed, you just need to integrate it with your shell. If you
use [GNU Bash](https://www.gnu.org/software/bash/), add this line to your
`~/.bashrc`:

```bash
eval "$(fzf --bash)"
```

After reloading your shell (for example, with `source ~/.bashrc`), `fzf` should
work. Test it by pressing Ctrl+r while your cursor is on the command line. You
should see something like this:

![fzf in action](./img/fzf-initial.jpg 'fzf in action')

## Save your favorites

Now create a new file in your home directory to act as a kind of bookmark list
for your commands. I'll call it `~/.bash_favorites`. Whenever you come across a
command that might be useful again in the future, add it to this file. You
don't have to do it immediately. Sometimes it takes a few days to realize how
useful a command was. As long as your history is configured to keep enough
entries, you should be able to find the command quickly. To test things out,
let's add this one to the file:

```bash
# Search recursively for warnings and errors, ignoring Git directories
grep -RInE --exclude-dir=.git 'ERROR|WARN' .
```

It's a good idea to add a short comment above each command explaining what it
does. That's especially helpful for a command like this one: it searches the
current directory recursively for `ERROR` or `WARN`, ignores `.git`
directories, and also prints filenames and line numbers. That way, you'll still
understand what the command does and why it uses each option when you come back
to it later.

## Combine history and favorites

Now it's time to make your carefully chosen commands easy to find. Add the
following below the first `eval` statement in your `~/.bashrc`:

```bash
__fzf_history_with_favorites__() {
    local selected

    selected=$(
        {
            history | tac | sed -E 's/^ +[0-9]+ +//'
            grep -vE '^[[:space:]]*(#|$)' "$HOME/.bash_favorites" 2>/dev/null
        } |
            awk '!seen[$0]++' |
            fzf --no-preview --query "$READLINE_LINE"
    ) || return

    READLINE_LINE=$selected
    READLINE_POINT=${#READLINE_LINE}
}

bind -x '"\C-r": __fzf_history_with_favorites__'
```

The `__fzf_history_with_favorites__` function combines your command history
with the entries in `~/.bash_favorites`. It removes blank lines and comments
from the favorites file and deduplicates entries across both sources. Then it
passes the list to `fzf`. From now on, pressing Ctrl+r lets you search both
your history and your favorites with the fuzzy finder (don't forget to source
your `.bashrc`). You should now see the `grep` command from our example among
the `fzf` suggestions.

## Configure your history properly

Before I forget, check how your command history is configured. It's often
limited to 1,000 or even just 500 entries by default. Back when Linux was new,
storage was limited, so command history was kept small, too. Storage isn't a
limiting factor anymore. Here's how I've configured my history:

```bash
HISTCONTROL=erasedups
HISTFILESIZE=5000
HISTSIZE=5000
```

The `erasedups` setting prevents commands that are already in your history from
being saved again.

## Keep it in a Git repository

You might be wondering: why not just increase the history limit to a million?
The main reason is that your history is fragile. If your operating system
suddenly fails and your files become inaccessible or get deleted, your history
is probably gone, too. Think of your command history as being like your
browser's search history. Every now and then, that gets cleared as well.

To make sure you don't lose your command favorites, you can track them in a Git
repository and symlink them with a tool like [GNU
Stow](https://www.gnu.org/software/stow/). Here's one way to do it:

```bash
# Set up the Git repository
mkdir -p ~/personal_setup/bash_favorites
cd ~/personal_setup
git init -b main

# Move the existing favorites file into the right directory
mv ~/.bash_favorites ~/personal_setup/bash_favorites/

# Track the favorites file
git add bash_favorites/.bash_favorites
git commit -m "Add bash favorites"

# Symlink the favorites file into your home directory
stow bash_favorites
```

You can then back up the repository on a Git hosting service of your choice
(for example, with `git remote add origin ...` and `git push -u origin main`).
Depending on how sensitive the commands in `~/.bash_favorites` are, you should
use a private repository: shell commands can contain passwords, tokens, or
other confidential information.

## tl;dr

`fzf` turns your shell history into a convenient, searchable command library.
You can also save especially useful commands, with short comments, in
`~/.bash_favorites` and search them alongside your history with Ctrl+r. A
larger history limit keeps commands around longer, while a Git repository
preserves your favorites even if you switch systems or lose data. With very
little effort, you can build a personal command-line reference that will be
there when you need it.
