---
title: 'When Users Finish Your Design'
date: '2026-07-31'
status: 'published'
category: 'Essay'
tags:
  - 'software'
  - 'usability'
  - 'design'
  - 'ux'
  - 'public-sector'
coverImage: '/img/blog/irritating-sign.jpg'
---

A few weeks ago, YouTube recommended a video that I haven't been able to stop
thinking about: Kate Canales' TED Talk on the [unexpected brilliance of
makeshift signs](https://www.youtube.com/watch?v=5CvlKCBrPHI){:target="\_blank"}.
She shows photos of signs someone put up because the original design wasn't
intuitive enough. “Push then pull.” “This is a light switch.” “Use other door.”
Small corrections to reality, often attached with tape.

![Images from Kate Canales' talk](./img/makeshift-signs.png 'Makeshift signs on a light switch and a door')

Kate, a designer and professor, sees more than bad design in these signs. She
sees people stepping in to fix what didn't work in the original design — and she
calls the people who made the signs designers, too. When I watched the talk, it
felt strangely familiar. I'd noticed signs like these months earlier, right
where my own work meets the people who use it.

## My work

I work as a software developer for the City of Munich. My team and I build and
maintain the [software for online
aappointments](https://github.com/it-at-m/eappointment). Residents can easily
book appointments through [muenchen.de](https://stadt.muenchen.de/buergerservice/terminvereinbarung.html),
but some services can — or must — also be booked in person. In those cases, people
use a kiosk terminal: a touchscreen and ticket printer where they can take a
number without having booked online. Call displays in the waiting areas show
which numbers are being called.

So far, so good.

At least on paper. As a developer, you mostly see how the software is used
through tickets, logs, and feature requests — not by being in the waiting room
yourself. Our customers (in addition to residents) are departments within the
largest municipal administration in Germany. There's a hierarchy between
someone's frustration at the counter and the ticket that reaches our backlog,
and a lot can get filtered out along the way. Earlier this year, our team
resolved to spend time observing how the software is actually used at different
customer sites and where people run into trouble. When we visited a few
departments a couple of months ago, we saw something that never appeared in a
ticket: signs everywhere.

Here are a few of my personal highlights:

## Sign 1

![You can practically feel the frustration.](./img/sign-example-1.jpg 'Sign on the kiosk: Press once and wait for your number to print')

A clear, unmistakable message in a commanding tone: click the service you want
once, and only once. Our test devices had taught us that printing takes a few
seconds. Someone using the kiosk for the first time might be a little less
patient. To us, this sign was a prompt to add feedback to the interface to show
that the ticket number is being printed.

## Sign 2

How about this one?

![The English translation was missing, so this sign steps in.](./img/sign-example-2.jpg 'Bilingual information about death certificates at a ticket machine')

This one seems to be about showing the available service in English. Our
software supports multiple languages, but nobody had told us that this location
needed English. If we hadn't visited in person, we might never have found out.
The person who made the sign also seems to have put a lot more effort into
matching the official branding.

## Sign 3

Here's another example that's almost a user guide:

![The sign compensates for what our design failed to communicate.](./img/sign-example-3.jpg 'Sign at a ticket machine: If you already have an appointment, do not take another number')

The purpose of this sign is to stop people with an existing online appointment
from printing an additional waiting-room ticket. Otherwise, they'd end up with
two appointments. This was another situation that had never occurred to our
team. We assumed it was obvious that people who'd booked online wouldn't take a
second ticket in person.

## One more

Finally, here's a snapshot that has nothing to do with our software but makes
it clear that signs are a common sight in public offices.

![Several printed notices at a vehicle registration office counter](./img/sign-example-4.jpg 'Several printed notices at a vehicle registration office counter')

## The realization

For someone like me, who builds software for the public, makeshift signs aren't
just “lovely, human problem-solving,” as Kate calls them. They're the most
honest bug reports you'll ever get — if you're willing to go on site, observe,
and talk to the people there.

A few things really stayed with me:

1. **Signs are symptoms, not causes.** A note on the wall is almost never a
   sign that people are “too stupid.” It's an unmistakable indication that the
   software or process isn't intuitive at that point.

2. **The developer's logic rarely survives the waiting room.** When we're
   building software, we think in terms of system states, data records, and
   clean click paths. People at a government office are dealing with stress,
   time pressure, and uncertainty. The most logical flow is no use if it isn't
   understood in the real world.

3. **The real design work often happens on site.** People in the service offices
   can't wait for the next software release to solve their problems. They fix
   them immediately — with a laminator, tape, and a marker. In that sense, these
   signs are free, highly valid prototypes.

## What now?

Kate starts her talk intending to collect examples of bad design, but comes
away with a different realization: to her, the signs are evidence that we still
need each other in the real world to figure out even the simplest things (“Do I
push or pull this door?”). Someone took the time to leave a note to make things
a little easier for the next person. I love that thought, but as someone who
actually writes the software behind these signs, it isn't quite enough for me.
I can't be satisfied with people on site patching our gaps with tape.

What's changed for us since then is pretty simple: we get out of the office
more often. An afternoon in a waiting room tells us more about our software
than a quarter full of tickets. The signs weren't an accusation; they were more
like an invitation. Someone had taken the trouble to describe a problem so
clearly that a piece of paper and some tape could solve it. The least we can do
is read that description and make sure no sign is needed next time.
