---
title: 'Your Home Is Smarter Than You Think'
date: '2026-10-31'
status: 'published'
category: 'Essay'
tags:
  - 'smart-home'
  - 'home-assistant'
  - 'automation'
  - 'zigbee'
  - 'diy'
  - 'raspberry-pi'
coverImage: './img/smart-home-cover.png'
---

For a long time, I thought smart homes were only for people with modern houses
that had been designed to be “smart” from the start. I also assumed that
setting one up would take a lot of time and money, and that I'd need a bunch of
different apps to control everything. Those assumptions probably came from
buying a “smart” Philips LED strip for about €40 back in July 2025 and finding
that I could only control it with the Hue app. To connect it to Google Assistant
or Amazon Alexa, I'd have had to spend another €45 or so on the Philips Hue
Bridge. I was too stingy for that — fortunately, as it turned out.

That changed earlier this month when I started digging into my FRITZ!Box. I
learned that you can set up DNS filters to block things like ads.[^1] While I
was exploring, I happened to notice the “Smart Home” section in the FRITZ!Box
interface.[^2] It didn't take long to find the option for pairing Zigbee
devices. The word “Zigbee” rang a bell. Hadn't I heard it somewhere before? I
climbed up to our attic to check the packaging for the LED strip (yes, I'm one
of those people who keep boxes). And there it was, in black and white: Zigbee.

![Hue is Zigbee-compatible!](./img/hue-zigbee.jpg 'Hue packaging')

Three ChatGPT prompts later, I'd added the LED strip to my home network through
the FRITZ!Box interface. That was a real wow moment for me. I could now switch
the lights on and off using the FRITZ!App Smart Home. To my surprise, it was
much faster than the Hue app. With Hue, I always had to wait several seconds
after opening the app before I could control the lights. Bye-bye, Hue app!

![Zigbee through the FRITZ!Box](./img/fritzbox-zigbee.png 'Zigbee through the FRITZ!Box')

I soon found out that I could also create simple automations through the
FRITZ!Box. Since I'd attached the LED strip to the back of my desk, my first
idea was to turn it on or off depending on whether my PC was on. Unfortunately,
the online status of a device on the home network — in this case, my PC — wasn't
available as a trigger for a routine. And the options for useful automations
were pretty limited otherwise, too.

That wasn't a big deal, though. A little research led me to Home Assistant,[^3]
and wow... I was blown away. The possibilities for automation seemed almost
endless. There was so much to explore and try out.

What surprised me most was that Home Assistant had already discovered a whole
range of integrations on its own. Integrations are software components that let
Home Assistant connect to other software and platforms.[^4] For example, Home
Assistant found my printer automatically through its “Internet Printing
Protocol (IPP)” integration.

It also found my electric toothbrush and digital bathroom scale through their
respective integrations — without me having to lift a finger.

<figure>
    <img src="./img/home-assistant-toothbrush.png"
         alt="Toothbrush in Home Assistant">
    <figcaption>
        My toothbrush alone has nine real-time sensors, covering everything
        from battery level and brushing mode to how much pressure I apply while
        brushing.
    </figcaption>
</figure>

And that's the main thing I've learned on my Home Assistant journey so far:
your home is often smarter than you think. And with Home Assistant, _I_ have
full control over _my_ devices — not the manufacturer, whose cloud service I
might even have to pay for. So what are you waiting for? Grab a Raspberry Pi
and see what Home Assistant finds in your home!

[^1]: Thanks to [heise and c't for the
inspiration](https://youtu.be/2wV86EHBGpY?si=FGZ7mNsySWbpb7vQ&t=232).

[^2]: Your FRITZ!Box needs to be running FRITZ!OS 7.50 or later to show Zigbee
devices in its interface (see the [FAQ](https://fritz.com/apps/service/zigbee/4088_Zigbee-FAQ)).
A comprehensive list of FRITZ!Box devices and their latest FRITZ!OS versions is
[available here](https://fritz.com/pages/status-produktunterstuetzung). You can
find a list of all Zigbee devices supported by FRITZ! [here](https://fritz.com/pages/zigbee).

[^3]: [Home Assistant](https://www.home-assistant.io/) is now _the_ standard
for local, cross-brand smart-home automation. If you'd like to get started, I
highly recommend [this video](https://youtu.be/VJqUzFei8-o) — it helped me a lot.

[^4]: You can learn more about Home Assistant's concepts and its initially
unfamiliar terminology [here](https://www.home-assistant.io/getting-started/concepts-terminology).
