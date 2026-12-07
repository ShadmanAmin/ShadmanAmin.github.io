---
title: "What the Wildlife Taught Me About Sensor Setup"
description: A field note on the gap between a system that works and a system that keeps working, written mostly while replacing cable.
cover: /assets/img/covers/bleedingoak.jpg
tags: [fieldwork, hardware]
---

There is a version of fieldwork that exists in the methods section,
where instruments are *deployed* and data is *collected*. Then there is the
version where you drive two hours, hike the last stretch because the road has
become a creek, and find that something with teeth has spent the winter
redesigning your wiring harness.

I've now replaced enough cable at the Dangermond Preserve to have opinions.

## The site will throw everything it has against you

In three field seasons, I don't think a single sapflow probe has failed on its
own terms. What fails is everything around it: the cable run, the connector,
the enclosure seal, the strain relief, the mounting that was fine until the
branch it was attached to moved four centimetres.

The sensor design could surely use an upgrade too, but the real lesson was realizing that
the thing you spend your time designing and the thing that decides whether your
system stays up are usually different objects.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/chewedcable.jpg' | relative_url }}" alt="Cable insulation stripped away by an animal" loading="lazy">
  <figcaption>Exhibit A.</figcaption>
</figure>

## What I do differently now

A few things that have survived contact with reality:

- **Assume the cable is the weak point, and make it replaceable in the field.**
  A connectorised run that a cold, tired person can swap in ten minutes beats
  an elegant sealed one that requires a bench.
- **Go wireless wherever possible.** It's surprising people don't appreciate LoRa
  (long-range, low-power radio) more.
- **Armour the cable runs that touch the ground.** Protective conduit is heavy
  to carry in, and cheaper than a lost month.
- **Log locally, always.** A station that keeps writing to its own storage when
  the connection drops turns a data loss into a data delay. This one change has
  recovered more of my dataset than any other.
- **Design the enclosure as habitat.** Not to keep animals out (you'll lose
  that fight), but so that when something moves in, it can't reach anything
  load-bearing.

## The part I didn't expect

The maintenance cycle changed how I read my own data. When you personally
replaced the connector on node four in March, you look at the sudden jump in
node four's March data differently than if you'd inherited it as a spreadsheet.

I wouldn't describe hiking a battery bank up a hill as a *research method*.
But knowing exactly which of my measurements I trust, and why, comes almost
entirely from having been the one standing there when it broke.
