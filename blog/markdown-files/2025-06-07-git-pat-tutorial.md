---
title: 'Secure Git Authentication with Personal Access Tokens: A Practical Guide'
date: '2025-06-07'
status: 'published'
category: 'Tutorial'
tags:
  - 'git'
  - 'credentials'
  - 'access-token'
  - 'authentication'
  - 'security'
  - 'development'
  - 'best-practice'
coverImage: '/img/blog/git-credential-manager.jpg'
---

Personal access tokens are a pain point for many developers. They're often
seen as a necessary evil — another step in the workflow that takes time and can
lead to security problems if handled incorrectly. Still, they're essential for
secure access to Git repositories and APIs, and are a safer, more flexible
alternative to passwords.

The good news is that setting them up doesn't have to be complicated! In this
guide, I'll show you how to configure and manage Git personal access tokens
(PATs) securely and efficiently, without the headache.

## Creating a token

This guide focuses on GitLab and GitHub, the two most popular Git hosting
platforms. Both make it quick and easy to generate personal access tokens.

> If you already know how to create PATs, feel free to skip this section.

::HeadingWithIcon{icon="mdi:gitlab" level="3"}
GitLab
::

1. Click your profile picture and choose **Edit profile**.
2. Click **Access tokens** in the left-hand sidebar.
3. Click **Add new token**.
4. In addition to **Token name**, **Token description**, and **Expiration date**,
   pay special attention to the **Scopes** you select (more on that
   [here](https://docs.gitlab.com/user/profile/personal_access_tokens/#personal-access-token-scopes)).
   Choose only what you need; for most people, `write_repository` should be
   enough.
5. Click **Create personal access token** and save the token somewhere secure,
   such as a password manager.

For more detailed information, see [the GitLab
documentation](https://docs.gitlab.com/user/profile/personal_access_tokens/).

::HeadingWithIcon{icon="mdi:github" level="3"} GitHub ::

1. Click your profile picture and choose **Settings**.
2. Click **Developer settings** in the left-hand sidebar.
3. Click **Personal access tokens** in the sidebar. You can choose between a
   **Fine-grained token** and a **Classic token**. GitHub recommends using
   fine-grained tokens whenever possible, so that's what we'll focus on here.
4. **Token name**, **Description**, **Resource owner**, and **Expiration** are
   self-explanatory. Under **Repository access**, you can choose which
   repositories the token can access. Only select the ones you actually need.
   For example, I create a separate token for each repository, which means
   choosing **Only select repositories**.
5. Under **Permissions**, you can configure the actual access rights. The
   [principle of least
   privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege)
   applies here, too. For ordinary development work, the following settings
   should be enough:
   - Repository permissions: Contents → Read and write
   - Repository permissions: Metadata → Read-only

For more detailed information, see [GitHub's
documentation](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

## What not to do

Now that the preliminaries are out of the way, let's use the token for local
development. Many documentation pages and discussion threads recommend doing
something like this:

```bash
# For GitHub
git clone https://<username>:<personal_token>@github.com/USERNAME/REPO.git
```

Or, if you've already cloned the repository using a username and password and
want to add a token afterward:

```bash
# For GitHub
git remote set-url origin https://<username>:<personal_token>@github.com/USERNAME/REPO.git
```

On closer inspection, both methods have a major drawback: the token is stored
in plain text (!) in your local Git configuration file, `.git/config`. It may
also end up in shell history or scripts, where it can easily be read. If you
also keep your other passwords in a plain `.txt` file, this may be just the
method for you — but everyone else should avoid it.

A better approach is to store the token securely. Luckily, Git has built-in
support for [credential
helpers](https://git-scm.com/doc/credential-helpers), which store credentials,
including PATs, in your system's secure credential store. A popular and
recommended option is [Git Credential
Manager (GCM)](https://github.com/git-ecosystem/git-credential-manager). It
comes bundled with **Git for Windows**, and can be installed separately on
other operating systems. GCM stores credentials securely:

- on Windows, in Windows Credential Manager;
- on macOS, in Keychain;
- on Linux, in the relevant Secret Service (such as GNOME Keyring).

Here's what you need to know and how to set up GCM for your system.

## Windows

Open Git Bash and run the following commands one after the other:

```bash
git config --global credential.helper manager
git config --global credential.useHttpPath true
```

**A couple of notes:** If you're using an older version of Git (earlier than
2.39), replace `manager` with `manager-core` in the first command. The second
command tells Git to consider not only the domain (such as GitHub) but also the
full HTTP path of the repository URL when storing and retrieving credentials.
This is especially useful if you use several repositories with similar URLs on
the same domain, because it helps Git match each set of credentials to the
right repository.

[//]: # (Add screenshot of Windows Credential Manager)

That's it. The first time you access a remote repository (for example, with
`git push` or `git pull`), Windows Credential Manager will display a login
window where you can enter your credentials. They'll then be stored securely
and used automatically next time, so you only need to enter them once.

## WSL

The process is very similar in WSL. The only difference is that you need to
specify the full path to the GCM executable as the `credential.helper`. Open
your WSL terminal and run these commands one after the other:

```bash
git config --global credential.helper "/mnt/c/Program\ Files/Git/mingw64/bin/git-credential-manager.exe"
git config --global credential.useHttpPath true
```

## Linux

First, download the [latest Git Credential Manager
tarball](https://github.com/git-ecosystem/git-credential-manager/releases/latest)
from the official GitHub repository (for example,
`gcm-linux_amd64.<version>.tar.gz` for 64-bit Linux). Then open a terminal and
run the following commands one after the other:

```bash
tar -xvf <path-to-tarball> -C /usr/local/bin
git-credential-manager configure
```

Next, apply a few configuration settings:

```bash
git config --global credential.credentialStore secretservice
git config --global credential.useHttpPath true
```

**A couple of notes:** The first command tells GCM to store your credentials in
the active Secret Service (such as GNOME Keyring). If you'd like to learn more
about Secret Service and keyrings, I recommend [this
article](https://itnext.io/what-is-linux-keyring-gnome-keyring-secret-service-and-d-bus-349df9411e67).
The second command tells Git to consider not only the domain (such as GitHub)
but also the full HTTP path of the repository URL when storing and retrieving
credentials. This is especially useful if you use several repositories with
similar URLs on the same domain, because it helps Git match each set of
credentials to the right repository.

That's it. The first time you access a remote repository (for example, with
`git push` or `git pull`), a suitable login window will appear so you can enter
your personal access token. It will then be stored securely and used
automatically next time.

<figure>
    <img src="./img/pat-dialogs.png"
         alt="Git Credential Manager login dialogs for a username, password, and access token">
    <figcaption>
        The first time an action requires authentication, Git Credential
        Manager opens a login dialog for the remote repository. You can enter a
        username and password or an access token.
    </figcaption>
</figure>

## Conclusion

As you can see, using Git access tokens securely isn't complicated. Git
Credential Manager lets you store and manage your tokens without leaving them
in plain text in configuration files or shell history. That saves time and
significantly improves the security of your development environment.
