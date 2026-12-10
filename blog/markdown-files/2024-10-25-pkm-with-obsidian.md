---
title: 'The Power of Simplicity: A Minimalist Approach to Digital Note-Taking'
date: '2024-10-25'
status: 'published'
category: 'Essay'
tags:
  - 'bottom-up'
  - 'markdown'
  - 'minimalism'
  - 'note-taking-app'
  - 'obsidian'
  - 'pkm'
coverImage: '/img/blog/desk-setup-comparison.jpg'
---

Do you regularly write things down? Thoughts, ideas, or something you've
learned and don't want to forget? If so, you probably know the problem: notes
get lost in endless folders, become hard to find, or lose their value in a
cluttered system. You're not alone. Research by Microsoft suggests that the
average employee spends 76 hours a year looking for misplaced notes or files.[^1]
Most of us face a similar problem in our personal lives. It's no wonder that
_Personal Knowledge Management_ — PKM for short — is becoming increasingly popular.
There are now countless tools for writing and organizing notes. None has shaped
my approach to note-taking as much as Obsidian.

In this article, I'll show you how Obsidian has fundamentally changed the way I
write notes, and why I believe this approach will stand the test of time.

## PK... what?

You might be wondering what PKM (Personal Knowledge Management) is all about.
PKM is the deliberate way we handle the information we encounter in everyday
life: books, articles, conversations, and ideas. The goal is to organize that
knowledge so it's not only easy to access, but useful, too. Digital tools such
as note-taking apps and knowledge bases play an important role, but the central
idea behind PKM matters even more: capture, process, and connect information
intentionally and systematically to build a personal network of knowledge.

Some people call PKM a second brain,[^2] because although our biological brains
are excellent at creative thinking, they're less effective at storing and
retrieving information. A PKM system can extend our cognitive abilities by
helping us organize knowledge and make it accessible, so we can put it to use.

<style>
.plant-div {
	display: flex;
	align-items: center;
	justify-content: center;
  margin-top: 3rem;
  margin-bottom: 3rem;
}

.plant-p {
    font-size: 3rem;
    color: #BA7B72;
    white-space: nowrap;
}

</style>
<div class="plant-div">
<p class="plant-p">🌱→🪴→🌳</p>
</div>

But knowledge isn't static; it grows and changes over time. In the PKM world,
this is often described as a digital garden. Notes — and the knowledge they
contain — are like plants. A thought is the seed; it needs time and care to grow
and develop. As in a real garden, not every idea is perfect or complete from the
start. Many notes are half-formed thoughts that mature and evolve over time.
This ongoing process of learning and adapting makes a digital garden a living
organism that encourages creativity and exploration. It grows with you.

So how do you put this idea into practice? That's where Obsidian comes in.

## Obsidian

Obsidian is a relatively new player in the note-taking app market. Inspired by
the volcanic glass of the same name, prized in the Stone Age for making tools
and weapons, Obsidian aims to be a durable and effective tool for managing
knowledge and ideas. Since its launch in 2020, the app has quickly made a name
for itself, and many people[^3] consider it the holy grail of PKM. But what sets
it apart from Evernote and the rest?

At its core, Obsidian is simply a Markdown editor. Notes are written in
Markdown (more on that [in a
moment](#markdown-magic)). The app also lets you link notes to one another and
visualize their relationships in an interactive graph. There are plenty of
plugins, both from Obsidian itself and from the community, that let you tailor
the app to your preferences. Beyond that, the software is completely free for
personal use and quick to install. No account, no cloud, no complicated setup.

<figure>
    <img src="./img/obsidian-vault.png"
         alt="Obsidian showing a file browser, a Markdown note, and the graph view">
    <figcaption>
        Obsidian's interface is minimalist and focused on what matters. On the
        left is a file browser, in the middle a rendered Markdown note, and on
        the right the graph view. There's also a mobile app for iOS and Android.
        _Image from [Obsidian](https://obsidian.md/)_
    </figcaption>
</figure>

Obsidian's guiding principle is that tools should adapt to the way each person
thinks, not the other way around.[^4] But recently I came to realize that this
noble manifesto isn't entirely true. Obsidian changed _my_ way of thinking. And
I'd like to show you how.

## Markdown magic

John Gruber created Markdown in 2004 as a markup language that would be easy to
read and write, and could be converted into HTML. The goal was to make it
possible for people without much technical experience to create formatted
content for websites.

The following...

```md
# My article

This is a simple paragraph explaining what Markdown is.

## Benefits of Markdown

- easy to read
- easy to write
- can be converted to HTML

[Learn more](https://www.example.com)
```

... is equivalent to this ...

```html
<h1>My article</h1>

<p>This is a simple paragraph explaining what Markdown is.</p>

<h2>Benefits of Markdown</h2>

<ul>
  <li>easy to read</li>
  <li>easy to write</li>
  <li>can be converted to HTML</li>
</ul>

<a href="https://www.example.com">Learn more</a>
```

... and is ultimately rendered like this ...

---

<p style="font-size: 3rem; font-weight: 700; line-height: 1; margin-top: 2rem;
margin-bottom: 1rem;">My article<p>

This is a simple paragraph explaining what Markdown is.

<p style="font-size: 2.25rem; font-weight: 700; line-height: 2.5rem;
margin-top: 2rem; margin-bottom: 1rem;">Benefits of Markdown<p>

- easy to read
- easy to write
- can be converted to HTML

[Learn more](https://www.example.com)

---

Markdown's simple, easy-to-understand syntax[^5] isn't just attractive to
bloggers and people who hate HTML. It's also a great foundation for taking
notes. Its minimalism helps you focus entirely on the content.

You might think that limitations on layout and formatting restrict creativity.
I think the opposite is true! Constraints often lead to more original
solutions, because they force the brain to find creative ways to work within
clear boundaries. An artist with a single pencil, for example, has to use
shading and line work to create special effects. That can lead to more striking
results than having an unlimited range of materials at their disposal.

Markdown also helps me stay in the flow[^6] — or get into it in the first place.
Instead of constantly navigating context menus, choosing colors, or fiddling
with formatting, Markdown lets me focus completely on writing and thinking. I
can always tell whether my cursor is still inside a bold section or has moved
past it — something I can't always say about today's WYSIWYG editors.[^7] It's
hard to describe, but because there are so few formatting options, and they're
intuitive and simple (use `#` for a heading or `-` for a list item, for
example), they barely interrupt the flow of thought.

<figure>
    <img src="./img/keyboard-mind-extension.jpg"
         alt="Hands typing at a computer keyboard">
    <figcaption>
        When I'm in a Markdown flow, it feels as though I'm transferring my
        thoughts straight onto the screen.
    </figcaption>
</figure>

Obsidian takes this a step further. With Live Preview (WYSIWYG, but much better)
and well-designed keyboard shortcuts for things like multiple cursors and
moving entire blocks of text, Markdown becomes a joy to write in. The keyboard
feels like a natural extension of your mind. Almost as if you were Albus
Dumbledore, putting your thoughts straight into the Pensieve with a wand — Markdown
magic.

## Organic growth

I used to keep all my notes in folders. To be precise, I'd create one or more
folders and subfolders before I even started taking notes. Most of us feel the
urge to put things in specific folders so we can supposedly find them more
easily later. We're taught to sort and categorize things as early as
kindergarten, whether by color, shape, or subject. Those early experiences shape
how we approach organization and structure later in life. And there's nothing
inherently wrong with order and structure. But when it comes to organizing
notes, I don't think a top-down approach — creating folders first, then writing
notes — is ideal.

Imagine you've read a range of books over the course of a year and taken notes
on them. At the end of the year, you want to gather and organize your notes in
one place. The most natural thing might be to put them in different folders by
genre, subject, or author. Or perhaps you'd create one folder for novels, one
for nonfiction, one for biographies, and so on. You could then add more
subfolders to organize your notes by specific topics or categories.

![A wall of filing cabinets as a symbol of rigid filing systems](./img/massive-wall-filled-with-folders.jpg)

That might work well at first, but eventually you'll hit a wall. Once it takes
longer to decide which folder or subfolder a note belongs in than it takes to
write the note, the folder system becomes a drag on your creativity and
productivity. Later, when you want to find something, you'll have to click
through countless folders and subfolders, with no guarantee you'll find it.

Over time, you'll also notice that some notes cover several topics and don't
fit neatly into a single folder. The rigid structure forces you to squeeze your
thoughts into predetermined categories rather than letting them flow freely.
You lose valuable connections between notes and limit your ability to make new
discoveries.

Wouldn't it be better to let topics and categories emerge _naturally_? With a
bottom-up approach, you start with no structure at all. Once you've built up a
critical mass of notes — or simply feel the need to add a little structure — you
start comparing them and making connections.[^8] Tools like Obsidian let you
create those connections directly in your Markdown notes and view them as a
graph. The graph reveals clusters: groups of closely connected notes (see the
animation below). You can think of these clusters as folders, but with a key
advantage: they can overlap and their boundaries aren't rigid. These loose
associations are much closer to the way our brains store and link information.

<figure>

<video autoplay muted loop> <source src="/video/obsidian-timelapse.mp4"
type="video/mp4"> </video>

<figcaption>
The growth of my own Obsidian notes over time. The dots (nodes) are notes, and
the lines (edges) are links between them. The larger a node, the more links it
has. At first there were many isolated notes (orphans), but over time they
connected into a large network of knowledge.
</figcaption>

</figure>

Another benefit of the bottom-up approach is that it makes notes easier to
find. With a top-down system, you need to know and follow the entire path from
the root folder to the information you're looking for. A bottom-up structure
gives you several ways to reach it. Instead of asking, “Which folder did I put
this note in?” you can ask, “Which other notes or topics is this connected to?”
Of course, that only works if you link your notes well and/or use tags. It takes
some getting used to, but you'll soon notice how much more intuitive — and
enjoyable — it is to move through your content by association. It feels a bit
like the [Wikipedia
Game](https://en.wikipedia.org/wiki/Wikipedia:Wiki_Game), where you navigate
from one article to another using only links, except that this is your very own
personal Wikipedia.

## Notes that last

Beyond ditching rigid folder structures, Obsidian has also made me realize how
important it is to physically own your notes — as far as the word _physically_
makes sense for _digital_ notes. Since my notes are Markdown files on my
computer, I have full control over them. I decide how and where they're stored,
and I can access them anytime, even without an internet connection. Of course,
I'm also responsible for making regular backups so I don't lose my data.

A real PKM system shouldn't be tied to the life cycle of a note-taking app. It
should give you the freedom to manage your notes long-term and independently.
At a time when many tools use proprietary file formats[^9] or rely on cloud
services, it's reassuring to know that my notes are stored in an open,
future-proof format. That avoids vendor lock-in and means I'll still be able to
read and edit my notes years from now with minimal effort.

<figure>
    <img src="./img/old-ibm-pc.jpg"
         alt="Vintage IBM computer illustrating the longevity of plain-text files">
    <figcaption>
        If you want your notes to still be readable in 2060 or 2160, it's a good
        idea to save them in a format that can be read on a computer from the
        1960s.[^10]
    </figcaption>
</figure>

## tl;dr

Obsidian has shown me how powerful a minimalist approach to note-taking can be.
The combination of Markdown, links, and a dynamic bottom-up structure lets me
build a personal network of knowledge that grows and evolves with me. The best
part is that this approach isn't tied to a particular tool. Whether I switch to
another note-taking app tomorrow or edit my notes in a plain-text editor, the
underlying principles — and the Markdown files themselves — will still be there. So,
thank you, Obsidian!

Curious? Although this article is about general PKM principles, I wholeheartedly
recommend giving Obsidian a try. I'm sure it will change the way you think about
taking notes and organizing knowledge.

[Get Obsidian](https://obsidian.md/)

[^1]: Microsoft (2017), [The Innovator’s Guide to Modern Note Taking: How
businesses can harness the digital
revolution](https://info.microsoft.com/rs/157-GQE-382/images/EN-US%2017034_MSFT_WWSurfaceModernNoteTaking_ebookRefresh_R2.pdf)

[^2]: The term _second brain_ was popularized by [Tiago
Forte](https://fortelabs.com/) in his book [_Building a Second
Brain_](https://www.buildingasecondbrain.com/).

[^3]: Among others, by OpenAI co-founder [Andrej
Karpathy](https://x.com/karpathy/status/1761467904737067456).

[^4]: Obsidian (2024), [Manifesto](https://obsidian.md/about)

[^5]: The original Markdown specification is [available
here](https://daringfireball.net/projects/markdown/syntax). Several extensions
have since been developed; these are often called Markdown flavors. Obsidian
supports [CommonMark](https://commonmark.org/) and [GitHub Flavored
Markdown](https://github.github.com/gfm/).

[^6]: Flow, a concept developed by psychologist Mihály Csíkszentmihályi,
describes a state of deep immersion in a task, where you feel so focused and
motivated that you lose track of time and the work seems to move along
effortlessly.

[^7]: WYSIWYG stands for “What You See Is What You Get.” It refers to software
that lets you edit content in a form that resembles the final printed or
displayed result.

[^8]: Other tools let you link notes together, too, but none of the apps I know
of does this as well as Obsidian. Links are written directly in the Markdown
text by putting a note's name inside double square brackets. You can also link
to notes that don't exist yet, which fits the bottom-up approach. Obsidian's
graph view — probably its most distinctive feature — makes it easier to spot
connections that are harder to see in traditional tools like OneNote. See the
[Obsidian documentation](https://help.obsidian.md/Linking+notes+and+files/Internal+links)
for details.

[^9]: Tools such as Evernote, Notion, and Roam Research now support Markdown
syntax, but in most cases you still can't export your notes as native Markdown
files.

[^10]: [This
quote](https://obsidian.md/blog/new-obsidian-icon/#:~:text=If%20you%20want%20your%20writing%20to%20still%20be%20readable%20on%20a%20computer%20from%20the%202060s%20or%202160s%2C%20we%20think%20it%E2%80%99s%20important%20that%20your%20Obsidian%20notes%20can%20be%20read%20on%20a%20computer%20from%20the%C2%A01960s.)
wasn't written by me, but by Obsidian CEO Steph Ango.
