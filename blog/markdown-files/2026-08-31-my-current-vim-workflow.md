---
title: 'What I’ve Learned from a Year of Vim'
date: '2026-08-31'
status: 'published'
category: 'Essay'
tags:
  - 'vim'
  - 'neovim'
  - 'software'
  - 'productivity'
  - 'tools'
  - 'mastery'
coverImage: '/img/blog/neovim-home.jpg'
---

I've been exploring Vim for about a year now. It all started with an internal
Linux training course and a resolution to give the quirky text editor a fair
chance for at least a month. That month has turned into a year. In that time,
I've read _Learning the vi and Vim Editors_ by Arnold Robbins and Elbert Hannah,
watched countless videos about Vim and Neovim, and, above all, experimented a
lot.

This isn't meant to be a Vim tutorial or a complete list of its features. For
that, there's the user manual — and people who've been using Vim for decades.
Instead, I want to capture how I actually use Vim after my first year: Which
commands have become muscle memory? Which concepts do I find especially useful?
And which features do I know about but still don't think of in the moment?

This article is really a snapshot in time. In a few years, I may find some of
these habits clumsy or even downright silly. That's exactly why I want to write
them down.

## From file tree to direct search

Let's start with navigating between files. Right now, I still use a traditional
file tree quite often. For that, I use
[netrw](https://vimdoc.sourceforge.net/htmldoc/pi_netrw.html), Vim's built-in,
slightly dated file explorer. I press `-` to open the directory containing the
current file, then navigate through the project from there. `-` feels like the
most intuitive choice to me because it's also the default key for moving up one
level in netrw.

<figure>

![netrw in action](./img/neovim-netrw.jpg 'netrw in action')

</figure>

netrw is perfectly adequate for my needs. There are interesting alternatives,
such as [oil.nvim](https://github.com/stevearc/oil.nvim), which lets you edit a
directory like a regular buffer. You can then move, rename, or delete files in
much the same way as ordinary text. I find that pretty neat. Still, I try to
stick with the built-in tools for basic features whenever possible. In my
day-to-day work, I regularly deal with servers that have only Vim — or sometimes
just vi — installed. On those machines, I don't have any plugins.

At the same time, I'm trying to use the file tree less and less. In a project I
know well, I usually have a rough idea of which file I'm looking for. It's
faster to type its name directly into
[Telescope](https://github.com/nvim-telescope/telescope.nvim) than to click
through several directories. I use `find_files` to search for files and
`live_grep` to search for text across the project. I use both every day, even
though they probably cover only a small part of what Telescope can do.

<figure>

![Telescope in action](./img/neovim-telescope.jpg 'Telescope in action')

</figure>

So I mainly use the file tree when I want to explore an unfamiliar part of a
project and understand its structure. For everything I already know, I
increasingly rely on search. I also keep the few files I switch between
constantly in [Harpoon](https://github.com/ThePrimeagen/harpoon). Each tool now
has a fairly clear purpose: netrw for exploring, Telescope for finding, and
Harpoon for switching quickly.

## Moving around within a file

When people think of Vim, they probably think of `h`, `j`, `k`, and `l` first. I
still use `j` and `k` a lot, often with a count. If I want to move ten lines
down, I type `10j` instead of pressing the same key ten times. Relative line
numbers are essential for this. Without them, I'd have to count the distance
myself or do the subtraction in my head — neither is something I want to do while
programming.

I use `Ctrl-d` and `Ctrl-u` even more often to jump down or up by half a screen.
`gg` and `G`, for moving to the start and end of a file, have also become second
nature.

When the destination isn't visible, I usually search with `/`. Even over
relatively short distances, that's often faster for me than working my way
there with several motion commands. I also use `f`, but much less often.
Interestingly, I sometimes have to stop and think about which repeat command is
which: was it `n` for the next search result, or `;` for the next `f` match? I
hardly ever use the backward versions, `?` and `F`. Apparently, it's easier for
me to jump a few characters too far and then go back than to search in the
opposite direction from the start.

Marks are another concept I think is useful in theory. With `ma`, you can mark
a position; with `` `a ``, you can jump straight back to it later. In practice,
I rarely remember to use them. I feel much the same way about the jump list.

## Editing text

The moment Vim really started to make sense to me had less to do with
navigation than with text objects. Combinations such as `ciw`, `ci"`, and `ci(`
have become some of my most-used commands. I don't have to select a word or the
contents of a pair of parentheses and then delete them. Instead, I can say
directly what I want to change.

That's still Vim's greatest strength in my eyes. Individual commands can be
combined like parts of a language. `c` stands for _change_, `i` for _inside_,
and `w` for _word_. Put those three little pieces together and you get “change
the inside of this word.” The same idea works with quotation marks, parentheses,
paragraphs, and many other text objects. Eventually, you stop consciously
translating each letter.

My day-to-day work also involves fairly unremarkable commands: `yy` to copy a
line, `dd` to delete one, and `p` to paste. But these simple combinations show
why Vim starts to feel so fluid after a while. For many small edits, I don't
need to select anything or move my hands away from their usual position on the
keyboard.

One feature I learned only recently is `gq`. It reformats text, wrapping it to
the configured text width. In a Markdown file, for instance, I use `gqap` — _gq
around paragraph_ — to reformat the current paragraph.

## The underrated dot

One of my favorite Vim commands is the dot, `.`. It repeats the last change.
That doesn't sound especially exciting, but it works with almost anything.

For example, if I want to change the same word in several places, I search for
the first occurrence, change it with `ciw`, jump to the next match with `n`,
and repeat the change with `.`. After that, all I have to do is alternate
between `n` and `.`. I use the dot regularly, but I still feel as though I'm
not taking full advantage of it. I often realize only afterward that I could
have repeated a change much more easily.

Macros follow a similar idea, but take it a step further. You can record a
whole sequence of commands and play it back as many times as you like. Macros
are extremely useful when I recognize the right kind of problem. Recognizing
it is the hard part, though. I usually start making the same change by hand and
only realize on the fifth pass that a macro would have been useful.

## Vim and the command line

A large part of _Learning the vi and Vim Editors_ is devoted to the Ex editor,
which still lives beneath Vim's surface. Before reading the book, the little
command line that appears after a colon was mostly where I used `:w`, `:q`, and
occasionally `:split`. Now I have a much better understanding of how ranges,
commands, and regular expressions work together there.

I use search and replace especially often. With `:%s/search/replace/gc`, I go
through every match in a file and confirm each replacement individually. The
`c` at the end matters to me because it means I don't blindly change every
match. At the same time, using `:s` finally forced me to learn regular
expressions properly instead of looking up the syntax every time.

I find the connection to the Linux command line even more interesting. With
`:!`, Vim can run almost any available command. You can send a selected block
through `sort` with `!sort`, and the output replaces the original text. With
`:r !command`, the output of a command is inserted directly into the current
file. That gives you access not only to the editor's own features, but also to
tools such as `sort`, `jq`, and `column`.

If I need to use the shell directly, I suspend Neovim with `Ctrl-z`. After
running a shell command, `fg` brings me back to the editor. This close connection
between the editor and the command line is one of the things I like most about
Vim. Other graphical editors can run external programs, of course, but in Vim
it feels like a natural part of the editor rather than a feature bolted on
afterward.

## My current toolkit

Neovim itself is just the foundation of my setup. There are a few plugins I
wouldn't want to work without now. I've already mentioned Telescope, Harpoon,
and netrw. For Git, I use
[Lazygit](https://github.com/jesseduffield/lazygit) every day, launching it
directly from Neovim.

<figure>

![Lazygit in action](./img/neovim-lazygit.jpg 'Lazygit in action')

</figure>

Lazygit saves me from a lot of repetitive Git commands without hiding what's
going on behind the scenes. Every action is translated into a regular Git
command and shown in the command log. That means I can work comfortably while
still learning more about Git. I much prefer this to graphical interfaces that
make it hard to see which command has just been run.

My setup also takes care of LSP, autocompletion, formatting, linting, and
debugging. My full configuration is available in my public
[dotfiles](https://github.com/fabinatix/dotfiles/tree/main/nvim/.config/nvim).
It still changes regularly. That's one of the reasons I want to improve my Lua
skills: I want to understand the configuration better and adapt it to my
workflow more deliberately, rather than just piecing it together from examples.

## Things I know but rarely use

A year with Vim is more than enough time to learn about more features than you
end up using. Besides marks and macros, the main example for me is registers
other than the system clipboard. I know that I can put copied or deleted text
into specific registers and retrieve it later. In practice, though, I usually
use the simplest option.

I've also tried folds with `zf`, `zo`, and `zc`, but haven't made them part of
my daily routine. The same goes for insert-mode completion with `Ctrl-x`,
abbreviations with `:ab`, spell checking with `:setlocal spell`, and the command
history with `Ctrl-f`. All of these features are useful. But I think of them
less often than I could use them.

I also regularly see people use `:norm` in videos. It lets you apply a
Normal-mode command to a whole range of lines. It seems like the sort of feature
I'd find really useful once I finally spend some time learning it properly. The
same goes for deliberately moving and resizing splits: I know it can be done,
but I don't reach for the right commands automatically yet.

In a year, I can read this article again and see what has stuck. Maybe I'll be
using marks every day, using `:norm` for changes I still make one at a time,
and shaking my head at `0i`. Or maybe not much will have changed and I'll still
be using the same twenty commands.

Either way is fine. Learning Vim doesn't mean memorizing every command. It
means gradually expanding your toolkit — and occasionally realizing that a
feature you've known about for months has suddenly become muscle memory.
