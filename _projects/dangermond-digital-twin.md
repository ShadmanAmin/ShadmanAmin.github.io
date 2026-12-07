---
title: Dangermond Digital Twin
subtitle: A live web map of my field site, showing the current status of each tree I'm monitoring.
year: 2025
status: Live
featured: true
cover: /assets/img/covers/landscapeview1.jpg
thumb: /assets/img/cards/layout-armycamp.jpg
role: Full-stack development (the server and the website)
stack: [Python, JavaScript, Web mapping]
links:
  - label: Open the live dashboard
    url: https://weather-dashboard-48ei.onrender.com/dashboard/
  - label: Built in the WAVEs Lab
    url: https://www.waveslab.org/
---

A sensor network that sends data home is useless if nobody can watch that data
come in. This is the window into my
[LoRa/Starlink field network]({{ '/projects/lora-starlink-observatory/' | relative_url }}):
an interactive "digital twin" (a live digital copy) of my study slope, where each
tree I'm monitoring shows up at its real position with its current status.
**It's a project still in progress!**
I built both halves: the server that takes in the incoming sensor data and
hands it out, and the map and dashboard you see in the browser.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/3d-remodelling-tree.jpg' | relative_url }}" alt="A three-dimensional reconstruction of an individual tree canopy" loading="lazy">
  <figcaption>A 3D model of one tree's canopy: the shape behind a single point on the map.</figcaption>
</figure>

<figure class="figure-wide">
  <video controls preload="none" playsinline
         poster="{{ '/assets/video/dangermond-aerial-view-poster.jpg' | relative_url }}">
    <source src="{{ '/assets/video/dangermond-aerial-view.mp4' | relative_url }}" type="video/mp4">
    Your browser does not support embedded video.
  </video>
  <figcaption>Where the data comes from: one of the weather stations on the slope, and the woodland around it.</figcaption>
</figure>

## Why do this?

There's no cell network at the Dangermond Preserve. Apart from outreach, the
practical point is to notice when a station stops reporting. The map shows it
straight away, which turns a silent data gap of several weeks into a scheduled
site visit. Given how far the site is from campus, that has probably saved more
data than any single analysis decision we've made.

<p><a href="https://weather-dashboard-48ei.onrender.com/dashboard/" rel="noopener">View the live dashboard &rarr;</a></p>
