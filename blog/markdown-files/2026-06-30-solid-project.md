---
title: 'The Most Exciting Idea on the Web That Almost Nobody Uses'
date: '2026-06-30'
status: 'published'
category: 'Essay'
tags:
  - 'web'
  - 'solid'
  - 'data'
  - 'sovereignty'
  - 'ownership'
  - 'decentralization'
  - 'privacy'
coverImage: '/img/blog/internet-cafe.jpg'
---

I just finished reading _This Is for Everyone_ by Tim Berners-Lee — the book in
which the inventor of the World Wide Web reflects on what the web has become
and what it was supposed to be. Much of it covers familiar ground: increasing
centralization, the power of big platforms, and the question of whether the
internet still serves the purpose it was designed for. But one idea really
stuck with me. It has been around for years, yet I'd never heard of it before.

It's called [Solid](https://solidproject.org/).

## The problem

At its core, Berners-Lee puts into words something many of us intuitively feel
but rarely say so clearly: your data should belong to you, not to corporations.

That sounds like a simple principle. In practice, it's another story. Our
fitness data lives with the tracker manufacturer. Our photos live with a cloud
provider. Our contacts are stored on a platform we might not even want to use
tomorrow. And if we switch? We have to start over.

For Berners-Lee, it isn't enough for data to technically belong to you. You
should be able to share it with others deliberately and without a lot of
friction — your fitness data with a hospital, your contacts with a new messaging
app, or your profile information with a social network. And you should be able
to move it easily from one provider to another, without manually exporting and
reimporting everything.

Here's an example from my own life: some fitness trackers charge you just to
see data that's more than a year old. Data that I generated myself, on my own
device. I find that outrageous — and it's symptomatic of a system where users
aren't owners of their own information, but tenants.

## The idea: pods

Solid — short for _Social Linked Data_ — is Berners-Lee's answer to this problem.
At its heart are so-called pods (_Personal Online Datastores_): personal online
storage spaces that belong to you and that you control.

A pod can hold all kinds of information: profile details in one pod, health
information in another, and blog posts in a third. Applications authenticated
through Solid can access that data if you, as the user, give them permission.
Nothing more, nothing less.

The key point is that a pod can live anywhere: on a local hard drive, a company
server, your own web space, or with a cloud provider. You decide where your
data is physically stored. The app you use doesn't have its own database. It
reads and writes to your pod.

The Solid ecosystem can be broken down into three parts:

1. _Solid Identity_ — a universal login for the decentralized web. Instead of
   creating a new account for every app, you use your Solid identity.
2. _Solid Pod_ — your personal data store. Photos, contacts, blog posts — it's all
   there, stored securely and under your control.
3. _Solid App_ — the applications you use. The difference is that they don't have
   their own database; they work directly with your pod.

This model means you can use multiple apps to manage the same data, and switch
apps without losing your information.

## Under the hood

As a software developer, I wanted to see how Solid works in practice — not just in
the concept description, but in the code itself. I started with the Solid
developer documentation's tutorial, [Building Your First Solid App with LDO &
React](https://dev.solidproject.org/guides/building_your_first_solid_app_with_ldo_and_react/).
It's a good way to work through the architecture step by step and understand
the ecosystem's abstractions through a concrete example.

To let different applications interpret the same data, Solid is built on the
_Resource Description Framework_ (RDF), a standard for formally describing
entities and the relationships between them. Working directly with RDF is
complicated, though. In the tutorial, LDO (_Linked Data Objects_) acts as a
bridge: the library presents data from the pod as typed JavaScript objects. The
structure of that data is defined using ShEx (_Shape Expressions_), similar to
a schema that specifies which properties a blog post or profile can contain.

Here's a simplified overview of how the pieces in the tutorial fit together:

```mermaid
flowchart TB
  subgraph Browser["React app in the browser"]
    Provider["BrowserSolidLdoProvider"]
    Header["Header\nLogin & profile"]
    Blog["Blog"]
    MakePost["MakePost"]
    Post["Post"]
    LDO["LDO + ShEx schemas"]

    Provider --> Header
    Provider --> Blog
    Blog --> MakePost
    Blog --> Post
    Header --> LDO
    MakePost --> LDO
    Post --> LDO
  end

  Identity["Solid Identity\nsolidcommunity.net"]
  Pod["Pod: fabipod.solidcommunity.net"]

  subgraph AppData["my-solid-app/"]
    PostContainer["Post container\n(UUID)"]
    Index["index.ttl\nRDF data"]
    Image["Image file\n(optional)"]
    PostContainer --> Index
    PostContainer --> Image
  end

  Header -->|"OIDC login"| Identity
  LDO -->|"Read & write\n(permissions required)"| Pod
  Pod --> AppData
```

The app doesn't have its own database. When a user logs in, they authenticate
through their Solid Identity. LDO translates the ShEx schemas into JavaScript
objects, and every post is stored as RDF in its own folder on the pod. Each post
has its own container, with an `index.ttl` file and an optional image.

My experiment resulted in a simple microblogging app that stores notes and
photos directly in my pod. The data lives at
[fabipod.solidcommunity.net](https://fabipod.solidcommunity.net/my-solid-app/269ebc6c-61d0-4c4d-91dd-ae959e167e9e/)
— visible, accessible, and mine. Not owned by a platform that could change its
terms of service tomorrow.

What impressed me most while browsing the data in my browser was that it didn't
feel futuristic. It felt like the web we could have had: structured, open, and
under the user's control.

## Why hasn't it caught on?

Here's the uncomfortable part. Despite the elegance of the idea, there seem to
be very few real-world projects using Solid at scale. That's not surprising:
companies whose business models rely on data silos have little incentive to
adopt a technology designed to break those silos down.

In my view, Solid can only take off if one of two things happens:

- governments introduce regulation requiring data portability and user control;
  or
- a critical mass of people decides that their data belongs to them — and
  demands it.

Neither seems likely right now. The big platforms have no incentive to
voluntarily give up their most valuable resource. And most users, understandably,
prioritize convenience over data sovereignty.

There's another important question, too: how do you stop services that can
access your pod from copying the data into their own silos? Permission lets an
app access your data, but it doesn't stop the app from copying it and using it
internally. Solid addresses where data is stored, but not necessarily how it's
used.

## An opportunity in the age of AI?

Maybe that will change in the age of AI. AI systems are especially powerful when
they know a lot about you. More context means better answers. The problem is
that today, this context ends up with OpenAI, Anthropic, and Google — not with you.

I can imagine people becoming more wary of trusting the big AI players with too
much personal information. If your personal knowledge model lived in your own
pod and you decided which AI could access it, that would be a fundamentally
different relationship between users and technology. Solid could then be more
than a storage solution; it could become infrastructure for sovereign AI.

Would that be enough to reach a critical mass? I don't know. But the logic is
convincing.

## Final thoughts

Solid isn't a new idea. Berners-Lee has been working on it for years. The
technology exists, tutorials are available, and community pods such as
[solidcommunity.net](https://solidcommunity.net/) are up and running. What it's
missing isn't the “how,” but the “why” — or, more precisely, widespread public
awareness that there's a problem worth solving.

I'm not a Solid evangelist. I don't know whether the project will ever take off.
But after reading Berners-Lee's book and building my first Solid app, I feel as
though I've discovered one of the most exciting ideas on the web. It's an idea
older than most of the platforms that dominate our lives today, and it asks us
whether we want to remain tenants on the internet — or become owners again.
