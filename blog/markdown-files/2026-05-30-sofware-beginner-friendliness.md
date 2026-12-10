---
title: 'Why Good Tools Shouldn’t Be Beginner-Friendly'
date: '2026-05-30'
status: 'published'
category: 'Essay'
tags:
  - 'software'
  - 'motivation'
  - 'productivity'
  - 'usability'
  - 'tools'
  - 'mastery'
  - 'vim'
coverImage: '/img/blog/clippy.png'
---

Let me start by saying this isn't a story about Vim. It's not a story about niche
tools in general, either. It's a critique of the ubiquitous dogma of
“beginner-friendliness.” This article is an attempt to understand why digital
tools need a learning curve, and how a clunky piece of software from the 1990s
changed my idea of what makes a good digital tool.

## The beginning

At the end of last year, I attended an internal Linux training course. One of
the topics we covered before moving on to the main material was the Vim text
editor. I'd heard of it before, but had never really looked into it. Why would
I? Until then, I'd managed just fine in my day-to-day DevOps work without Vim,
thanks to Nano.

Still, I decided to give Vim a chance. I knew there were people who could use it
so well that they looked more like wizards than programmers.

It didn't take long to discover how awkward it was to use. You couldn't just
start typing; first, you had to switch to Insert mode. To save what you'd typed,
you had to return to Normal mode and then press a colon to enter Command mode.
You could navigate with the arrow keys, but everywhere I looked people said you
should use H, J, K, and L instead.

## The resolution

Everything felt strange and unintuitive. But I kept going — there had to be a
reason this tool had survived since 1992.[^1] I decided to use Vim for at least
a month. But how? Replacing Nano with Vim is one thing. Replacing VS Code with
Vim is quite another.

Fortunately, I learned that Vim is more than an editor: there's Vim the
_editor_ and Vim _motions_. You can use Vim motions in almost any program,
including a browser, messenger, or IDE. There was also an extension for VS Code
that let me use Vim commands without giving up the IDE interface I was used to.

## The realization

That month has come and gone. In fact, it's been six months since I started
using Vim. It only really clicked a few weeks ago, though. I'm still a long way
from being a Vim expert, but I'll venture a preliminary conclusion:

> Vim is beginner-**un**friendly, but it is user-friendly.

That's not a contradiction.

Vim asks a lot of you. You have to be willing to stick with it, let go of old
habits, and try a new way of working. You have to accept an initial drop in
productivity before you can benefit from it. That's what makes it
beginner-**un**friendly.

But for those willing to make that effort, Vim offers an unparalleled user
experience. It's a bit like touch typing: once you've mastered it, you can type
almost as quickly as you speak. Vim is similar. Once the key combinations are
in muscle memory, I can edit text almost as quickly as I can think.

Vim is uniquely suited to the ergonomics of the hands.[^2] You hardly have to
move your fingers away from the keyboard's home row, and the mouse becomes a
minor character. I find that getting rid of the mouse is a huge productivity
boost and helps me get into a state of flow.

## The bigger picture

All this got me thinking. Why hasn't this philosophy — focusing on the user rather
than the beginner — made more of an impact on other digital tools we use every
day? Being a beginner at something is usually a temporary phase. And yet most
digital applications are designed primarily for beginners, with intuitive
interfaces that guide them along.

Being intuitive is now both a standard and a buzzword. Being efficient or
practical gets much less attention. I don't think intuitiveness is inherently a
bad thing. A website I visit only once a year should be intuitive. I want to get
where I'm going without having to think or read instructions; the barrier to
entry should be as low as possible. But for a tool I use every day, intuitiveness
isn't necessarily my top priority. I want maximum efficiency, precision, and
ergonomics — and ideally, some ability to adapt the tool to my needs. I'm willing
to invest time in a learning curve if, in the long run, the tool lets me work
faster, more smoothly, and with less friction.

<figure>
    <img src="./img/software-quadrants.jpg"
         alt="Software plotted by ease of use and frequency of use">
    <figcaption>
        My subjective map of familiar tools, based on how often they're used,
        how beginner-friendly they are, and how powerful they are (shown by the
        size of each circle). Tools aren't randomly distributed; they fall along
        a tension between frequency of use and ease of use. The most powerful
        tools are often the hardest to learn.
    </figcaption>
</figure>

I think this distinction between tools and everyday software is the key. Good
tools don't explain themselves. You have to learn to use them, like a musical
instrument. Why do we accept learning curves for instruments but not for
software? Good tools don't eliminate the learning curve. They make it worth the
effort. What if software weren't designed primarily to get as many people
started as quickly as possible, but to make its most committed users as capable
as possible?

Those are questions I've been asking myself lately.

## The eternal beginner

You might remember Clippy, the infamous paperclip from the old versions of
Microsoft Office. It's the perfect symbol of a problem with modern software: it
never lets its users graduate from being beginners.

Many apps do a great job of making your first experience as smooth as possible.
But the longer you use them, the more obvious it becomes that the software is
still optimized for the same beginner you were on day one. It never stops
patting you on the shoulder virtually (and asking if you'd like to write a
letter), instead of helping you grow with your skills.

Tools like Vim follow a completely different philosophy. They don't treat you
as someone who needs to get up and running as quickly as possible, but as
someone willing to get better. The learning curve isn't an accident. It's part
of the design.

Anyone who thinks users can't handle a tool that's difficult to learn is
underestimating the psychology of mastery. Paradoxically, steep learning curves
often create lasting loyalty and deep intrinsic motivation. Mastering a tool
that doesn't spoon-feed you creates a sense of pride and digital self-efficacy.
When software challenges us, we grow. When it under-challenges us, we get bored.

## Final thoughts

Vim is a great example of excellent design. It may be difficult to reach that
level of perfection, but there's a thing or two we can learn from it. A good
place to start would be to treat users not as helpless beginners, but as
capable craftspeople.

[^1]: Its predecessor, vi, has been around since 1976.

[^2]: To be precise, Vim itself wasn't adapted to the ergonomics of the hands.
Rather, this was the ADM-3A terminal used by Bill Joy (the creator of vi), whose
keyboard had arrow symbols printed on the H, J, K, and L keys (see
[here](https://en.wikipedia.org/wiki/Vi#/media/File:KB_Terminal_ADM3A.svg)).
