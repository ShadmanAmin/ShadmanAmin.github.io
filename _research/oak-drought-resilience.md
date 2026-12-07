---
title: Drought Resilience in Coast Live Oak Woodlands
subtitle: "My dissertation: how individual coast live oaks use water, tree by tree, on a hillside at Point Conception."
year: 2024
status: Ongoing
featured: true
cover: /assets/img/covers/landscapeview2.jpg
thumb: /assets/img/cards/landscapeview2.jpg
role: Project Lead, Dangermond Ecohydrology (WAVEs Lab / Earth Research Institute)
stack: [LiDAR, UAS thermal, Multispectral, Sapflow, HPC]
links:
  - label: Live field dashboard
    url: https://weather-dashboard-48ei.onrender.com/
  - label: Live digital twin map
    url: https://dangermond-map.onrender.com/
  - label: WAVEs Lab
    url: https://www.waveslab.org/
---

Coast live oak woodlands are a defining feature of the California coast, and
nobody can tell you with much confidence how an individual tree in one will
behave during a multi-year drought. Averages over a whole stand of trees hide enormous
variation: a tree on a north-facing slope and a tree sixty metres away on a
south-facing slope are living in different climates.

My dissertation goes straight at that gap, at the Jack and Laura Dangermond
Preserve at Point Conception. I've put instruments along a line of trees (a
transect) that runs from a north-facing slope to a south-facing one, and I
measure water use tree by tree.

<figure class="figure-wide">
  <video controls preload="none" playsinline
         poster="{{ '/assets/video/dangermond-aerial-view-poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/dangermond-aerial-view.mp4' | relative_url }}" type="video/mp4">
    Your browser does not support embedded video.
  </video>
  <figcaption>The field site from the air: up from a weather station enclosure, over the oak woodland, out to the Pacific.</figcaption>
</figure>

## The instruments

No single instrument answers the question, so I layer several that each fail
in different ways:

- **Repeated LiDAR (laser) scans** that map the 3D shape of the canopy and
  how it changes from year to year
- **Monthly drone flights** with a DJI Matrice 600 Pro carrying thermal and
  multispectral cameras, which give the temperature and greenness of each
  tree's crown
- **Sapflow sensors** that measure transpiration (the water a tree pulls up
  and lets out through its leaves) directly and continuously. They're our own
  UCSB.sapflow v1.5 hardware, adapted from the Beslity et al. (2022) Js⁵ design
- **Pressure chamber** readings of how water-stressed each tree is (its water
  potential), taken by hand. These are still the ground truth everything else
  gets checked against
- **A self-running radio network** of weather stations and soil moisture probes
  that sends its data over LoRa radio and Starlink to our lab servers, almost
  in real time

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/metstation.jpg' | relative_url }}" alt="A meteorological station installed at the field transect" loading="lazy">
  <figcaption>One of the weather stations on the transect, reporting in over LoRa radio.</figcaption>
</figure>

## Why I build the hardware myself

A lot of this project is things going wrong, so here's that part too. Wildlife
chews through the cables and moves into the protective boxes, so the site gets
re-outfitted every few months. When storms make the roads impassable, the
equipment gets hiked in. Sensors drift, readings come out off by amounts the
spec sheet promised they wouldn't, and a little electrical noise on one small
circuit board can quietly ruin a month of temperature and humidity records.

Because I build and maintain the hardware myself, I know which of those
happened, and when. Without that, I'd have no way to tell which odd bumps in
the data are the trees talking and which are my hardware acting up.

## Analysis

The drone imagery piles up faster than any laptop can handle, so I process it
on UCSB's GRIT computing cluster. The results feed both the water use analysis
for the canopy and a real-time dashboard, along with an
[interactive map](https://dangermond-map.onrender.com/) of the transect that
shows the live status of individual trees (**still a work in progress!**).
