---
title: 'Why Are There Still Two Pilots in the Cockpit?'
date: '2021-06-13'
status: 'published'
category: 'Essay'
tags:
  - 'autonomy'
  - 'aviation'
  - 'pros-cons'
  - 'single-pilot-cockpit'
coverImage: '/img/blog/vintage-plane.jpg'
---

I've been putting off this question for a while: in an age of increasing
automation, why are there still two people at the front of an airliner? Autopilots
have handled most of the flight for decades. The pilots still take care of
takeoff, landing, and taxiing, but that's about it. If you look at the automotive
industry and the push toward self-driving cars from companies like Tesla, it's
reasonable to wonder why human pilots haven't already become obsolete. But it's
not that simple. As a trained commercial pilot, I'm naturally a little biased,
and I know this debate isn't just about objectivity. It also involves status,
pride, and fear.

![A page from the Airbus A320 autopilot manual](./img/airbus-fcom.jpg)

First, I'd like to give you an overview of the current state of autonomy in
aviation. As I mentioned, the autopilot handles most of the flying. But
“handles” isn't quite the right word; “assists” is more accurate. The core
purpose of an autopilot is to reduce the pilots' workload so they can focus on
more important tasks, such as monitoring the flight, communicating, and making
decisions in an emergency. From a pilot's perspective, cruise is also a fairly
monotonous phase of flight that doesn't demand much hands-on flying.

![The Flight Control Unit (FCU) of an Airbus A320, which pilots use to control the autopilot.](./img/airbus-autopilot.jpg 'Autopilot controls in an Airbus A320')

Autopilots are not autonomous systems, though; they depend on pilot input.
Automation and autonomy are not the same thing. Even so, I think the idea behind
autopilots is important to this discussion. As we move toward single-pilot
cockpits, the pilot should remain at the center, supported by an autonomous
system that works alongside them — much like a copilot.

<figure>
    <img src="./img/garmin-autoland.jpg"
         alt="Switch for activating Garmin Autoland">
    <figcaption>
        Passengers can activate Autoland with the push of a button, then sit
        back and relax. _Photo by [Garmin
        Ltd.](https://discover.garmin.com/de-DE/autonomi/)_
    </figcaption>
</figure>

Back to the current state of the art. One semi-autonomous system already
installed in a small number of light aircraft is [Garmin
Autoland](https://discover.garmin.com/de-DE/autonomi/). Think of it as a
mechanical guardian angel. If the pilot becomes incapacitated, a passenger can
activate the system and the aircraft will land automatically. The autonomous
part is that the system chooses a suitable airport based on the wind, altitude,
and remaining range, and even contacts air traffic control.

<figure>
    <img src="./img/garmin-autoland-activation.jpg"
         alt="Flight information displayed during an automatic landing with Garmin Autoland">
    <figcaption>
        Autoland in action. Passengers are shown key flight information so they
        can see what the aircraft is doing. _Photo by [Garmin
        Ltd.](https://discover.garmin.com/de-DE/autonomi/)_
    </figcaption>
</figure>

US cargo airline FedEx has gone considerably further. In recent years, it has
run several experiments to test whether autonomous flights are feasible. The
first was a fully automated flight of a Cessna C208 — a relatively small aircraft
that FedEx uses on less busy routes — on June 30, 2020, with no pilot on board.
The second [test](https://theaircurrent.com/technology/fedex-and-sikorsky-quietly-begin-single-pilot-tests-for-cargo-airliners/)
began that spring in partnership with helicopter manufacturer Sikorsky. The two
companies are operating a modified ATR 42 — a short-haul turboprop — with just one
pilot. The fact that both experiments are being conducted with little publicity
shows how heated the debate around single-pilot cockpits and fully autonomous
aircraft has become.

<figure>
    <img src="./img/fedex-atr.jpg"
         alt="FedEx ATR 42 cargo aircraft">
    <figcaption>
        A FedEx ATR 42-300. _Photo by [The Air
        Current](https://theaircurrent.com/technology/fedex-and-sikorsky-quietly-begin-single-pilot-tests-for-cargo-airliners/)_
    </figcaption>
</figure>

Will pilots really become obsolete any time soon? It's a highly contentious
question, and you could probably devote an entire book to it. This article will
instead briefly lay out the main arguments in favor of that idea. In the next
part, I'll cover the arguments against it.

## Why pilots might not be needed for much longer

Autonomy is much easier to implement in aviation than, say, on roads, where
self-driving vehicles are already appearing. That might sound surprising given
how complex and varied flying is.

Three reasons spring to mind. First, aviation has a highly regulated and largely
standardized infrastructure around the world, making it an ideal environment
for autonomous systems. Apron markings, runways, airspace, procedures, and much
more are broadly similar almost everywhere, with a few exceptions — whether
you're in Europe, America, or Asia. Nothing in aviation is left to chance, from
communication with air traffic control and operating the aircraft to navigating
airspace. This makes things much easier for developers of future autonomous
systems. Second, flying allows for much larger tolerances. On the road, it
matters greatly whether a car is 30 cm to the left or right of the center line.
That kind of precision is less important in the air. Third, traffic in the sky
is very different from traffic on the road. Unlike cars, aircraft don't pass
within a few meters of each other, and airspace is much less crowded than roads.

![Aircraft taking off at sunset](./img/takeoff-sunset.jpeg)

Another reason machines could replace pilots is that, ideally, they make far
fewer errors. They don't make errors of execution (a person intends to perform
an appropriate action but performs it incorrectly, so the intended result isn't
achieved) or errors of planning (a person correctly performs an inappropriate
action, so the intended result still isn't achieved). Machines are also free of
several common human limitations:

- Automation complacency
- Confirmation bias
- Limited workload capacity and working memory
- Interruptions and distractions
- Fatigue
- Loss of situational awareness
- Loss of vigilance

It's no surprise, then, that [human factors were identified as a cause in 58%
of aircraft accidents](https://www.forschungsinformationssystem.de/servlet/is/483653/)
worldwide. Many of these cases can be attributed to crew fatigue. That said,
pilots have also prevented many accidents through their experience and flying
skills. That doesn't show up in the statistics, and people often forget it in
this debate.

The fact that systems capable of making autonomous decisions are already
installed on the world's largest passenger aircraft is another sign that pilots
may become increasingly dispensable. An Airbus-modified version of the Traffic
Alert and Collision Avoidance System, or TCAS, can take control and maneuver the
aircraft away from an impending collision. Previously, pilots had to disconnect
the autopilot and perform the evasive maneuver themselves. Another, simpler but
still autonomous system found on many modern airliners is Automatic Emergency
Descent. It is always armed and initiates an emergency descent automatically
when the difference between cabin altitude and flight altitude exceeds a
certain threshold.

<figure>
    <img src="./img/airbus-speedbrake.jpg"
         alt="Guarded switch for an automatic emergency descent">
    <figcaption>
        The emergency descent switch is behind a safety cover. _Photo by
        [FlightGlobal](https://www.flightglobal.com/programmes/a350-1000-features-automated-rapid-descent-capability/126225.article)_
    </figcaption>
</figure>

One final argument — or perhaps a question — about whether pilots are really needed
was put forward by Horst Findeisen, a longtime Star Alliance manager. It really
made me think:

> At a time when computers can land a NASA rover on Mars, without direct human
> involvement, through an extremely complex process, why should future aircraft
> still need two people in the cockpit?

![A concept for the NASA Mars Exploration Rover on the surface of Mars.](./img/nasa-mars-rover.jpg 'Illustration of a NASA rover on the Martian surface')

Those are probably the main arguments made by supporters of pilotless cockpits.
If you can think of anything else that belongs in this debate, share it in the
comments. In the next part, I'll discuss why pilots can't — and shouldn't — be
phased out today or in the foreseeable future.

Thanks for reading, and see you next time.
