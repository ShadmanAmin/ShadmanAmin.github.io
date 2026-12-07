---
title: UCSB.sapflow v1.5.2
subtitle: Our own sensors for measuring how much water a tree uses, based on a published design (Beslity et al., 2022) and built because commercial ones cost more than the budget allowed.
year: 2024
status: In use
featured: true
cover: /assets/img/covers/installing-sapflux1.jpg
thumb: /assets/img/cards/sapflux1.jpg
role: Hardware design, firmware, calibration
stack: [KiCAD, Arduino, MicroPython, Sensor calibration]
---

Sapflow sensors measure transpiration (the water a tree pulls up from the soil
and lets out through its leaves) directly, by tracking how heat moves through
the sapwood, the living outer wood of the stem. Commercial units are excellent
and priced accordingly. Kitting out a whole hillside of trees with them was never going
to happen on a graduate budget.

UCSB.sapflow v1.5.2 is our homemade alternative: a version of the Js⁵ design
from Beslity et al. (2022), adapted to the enclosures, power supply and radio
link at Dangermond. The first sensors were built valiantly by [Michael Burnett](https://scholar.google.com/citations?user=jHubFWwAAAAJ&hl=en) and his army of undergrads. I took the liberty of continuing the redesign and adding LoRa radio, but
98% of the hard work was done by my undergrad research assistant [Jack Driscoll-Natale](https://jackdrna.org/), a true superstar.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/installing-sapflux2.jpg' | relative_url }}" alt="Installing a sapflow sensor into the sapwood of an oak" loading="lazy">
  <figcaption>Installation. The sensor has to sit in the sapwood, not the heartwood, and the tree gets a vote.</figcaption>
</figure>

## What the work actually involved

Most of the work in adapting a published design is everything around the
circuit diagram: matching the probe shape to the tree species, getting a
temperature reference that stays steady through a coastal day-and-night cycle,
and calibrating against pressure chamber measurements taken on the same trees.

Sensors that report plausible numbers and sensors that report correct numbers
look identical until you check. Most of the effort here went into testing, and into separating
real signal from noise. That's especially important because the method we use to turn heat readings
into sap flow (the Heat Ratio Method) shows very little fluctuation, which makes it prone to
large uncertainties.
