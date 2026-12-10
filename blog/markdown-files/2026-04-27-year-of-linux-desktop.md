---
title: 'The Penguin Against the Tide'
date: '2026-04-29'
status: 'published'
category: 'Essay'
tags:
  - 'desktop'
  - 'linux'
  - 'operating systems'
  - 'windows'
  - 'wsl'
coverImage: '/img/blog/penguin-above-the-sea-of-fog.png'
---

It's been almost exactly a year since I installed Linux on my laptop. Until then,
I'd been a mostly happy Windows user. Sure, Windows wasn't perfect, but it was
stable and almost every program worked without a problem. So why switch?

## My Linux journey

It all started with WSL. WSL stands for _Windows Subsystem for Linux_ (though
_Linux Subsystem for Windows_ would make much more sense to me). It's a Linux
runtime environment built into Windows that lets you run Linux command-line
tools and applications without the overhead of a traditional virtual machine or
dual-boot setup. Over the years, I came to appreciate this integration during
my business informatics degree — and especially in my work as a software
developer. I had the best of both worlds: Windows's broad compatibility with
desktop applications and the power of the Linux command line through WSL.

![Windows Subsystem for Linux (WSL)](./img/wsl.png 'WSL')

After graduating and getting deeper into software development, I noticed that
almost my entire workflow — from Git and VS Code Remote to Docker containers — was
happening in Linux. Often, the first thing I did after logging in was open WSL.
Windows was starting to feel like a subsystem running on top of Linux (maybe
Microsoft was right about the WSL acronym after all).

That got me wondering whether I could use Linux as my operating system outright.
Linux wasn't new to me. My first PC ran Ubuntu because my dad wanted a little
more control over what I was doing (that was much harder to manage on Windows).
So I decided to take some storage away from Windows on my personal laptop and
give the freed-up space to Ubuntu. With that dual-boot setup, I had the best of
both worlds again. I also liked the idea of my Surface Laptop having to power a
Linux distribution from now on.

Copilot+ PC? No, thanks. Linux+ PC? Hell yeah.

## Linux has grown up

After a while, I realized I was booting into Windows less and less. If I needed
to edit an Excel file, I could use the online version in my browser (which you
can now do without a Microsoft 365 subscription). More generally, it hit me
that almost everything happens in a browser these days. It feels like every
piece of software is now a web app — even programs that look like traditional
desktop applications. That means the operating system and compatibility issues
are fading into the background. As long as I have a reasonably up-to-date
browser, I can do most of my day-to-day work regardless of the operating
system. On top of that, Flatpak and similar tools have elegantly solved the old
problem of “dependency hell.” Applications run in a kind of sandbox and bring
their own libraries with them. No more conflicts with the rest of the system,
no worrying about updates — it just works. And gaming hasn't been a reason to
avoid Linux for a long time, thanks to projects like Proton and the Steam Deck.
So, has the _Year of the Linux Desktop_ — the tech community's decades-old
running joke — finally arrived?

For me, yes! I've now completely removed Windows from my personal laptop, and I
haven't regretted it for a second. Ubuntu is history, too. I replaced it with
[Fedora](https://fedoraproject.org/), which makes much more sense for me as a
developer. (Fedora is upstream of Red Hat Enterprise Linux, the foundation
running on millions of company servers. How cool is that?) Paired with the
tiling window manager [Hyprland](https://hypr.land/), my setup is both
functional and easy on the eyes. Even the GNOME desktop environment that comes
with Fedora out of the box can hold its own against macOS and the rest. It all
feels calm, clean, and intuitive.

![GNOME desktop looks pretty slick these days, don't you think?](./img/gnome-laptop.webp 'GNOME desktop')

## The bazaar beats the cathedral

When I look at Windows or macOS these days, I sometimes feel Linux doesn't have
to do much to become more popular. A flood of features — driven less by what users
need than by strategic pressure — can make these systems feel as though they're
constantly being expanded, rebuilt, and repositioned, often without a clear
benefit to the people who use them every day. The current AI hype only makes
this more obvious. New assistants and features suddenly appear everywhere, not
necessarily because anyone needs them, but to say: “Hey, we can do AI, too.”

This way of building software isn't new. In _The Cathedral and the Bazaar_,
Raymond describes the cathedral model as a system planned centrally, controlled
by a few people, and developed in large, deliberate steps. Right now, it feels
as if the architects of these cathedrals are so worried about being left behind
in the AI race that they're bolting random flashing billboards onto their Gothic
facades. (Even the architects seem to be starting to realize this, if you read
between the lines of this [Windows Insider blog
post](https://blogs.windows.com/windows-insider/2026/03/20/our-commitment-to-windows-quality/).)

![The cathedral and the bazaar](./img/cathedral-vs-bazaar.jpg 'The cathedral and the bazaar')

Linux, by contrast, works like a bazaar: lots of small contributions emerge in
response to the community's real needs. That doesn't always result in instant
perfection, but it does lead to steady improvement.

> Windows can be a piece of shit sometimes and it's constantly getting worse.
> And Linux can be a piece of shit sometimes and it's constantly getting better.
>
> ~ [The WAN Show, March 20, 2026 – 1:06:03](https://www.youtube.com/live/4PKfzGPZ2_A?si=TbButkA_EenGmvj7&t=3963)

A bit exaggerated, sure. But it's hard to miss the trend.

## It's in your hands

In the end, it isn't about which logo appears when your computer boots, or
whether you can change every little detail of your system. It's about whether
your computer is a tool that serves you or a platform where you're merely a
guest.

Windows and macOS are starting to feel like rental apartments: you can live
there, but you can't paint the walls, and the landlord drops by uninvited to
install new tracking sensors or rearrange the furniture. Linux, on the other
hand, is your own home. Sure, sometimes you have to fix the roof yourself, but
every line of configuration belongs to you.

## The “just for fun” factor

But do you know the real reason I won't go back? It's not just control or
privacy. It's the fun.

Linus Torvalds called his book about the creation of Linux _Just for Fun_. He
didn't build the system to overthrow a world power or found the next big tech
company. He did it because he could — and because creating things that work
exactly as you imagine is a lot of fun.

I can feel that spirit in every corner of Linux. I can configure everything the
way I want. The possibilities are endless. Nobody is holding my hand. Instead,
I'm invited to figure things out for myself and learn something along the way.
Come to think of it, it reminds me of a good Zelda game. Linux seems to have a
kind of built-in gamification. Or maybe that's just the nerd in me talking.

All of this doesn't always make me more productive. But it's fun! It's the
digital equivalent of tinkering with a classic car in the garage on a weekend.

## An invitation to stay curious

I'm not trying to convert anyone. We all live in our own tech bubbles. If you're
happy with Windows, or the Apple ecosystem makes your daily life easier — go for
it! But if you feel as though you're gradually losing control of your most
important tool, it may be time to look beyond the familiar. Thanks to live USBs,
it's never been easier to try Linux without making a commitment.

For me, switching was a genuine aha moment. It brought me back to the idea that
probably got all of us started in the first place: the joy of discovery.

The penguin may look small in the surf next to the tech giants, but it can swim
remarkably well. And the water? It's wonderfully refreshing.
