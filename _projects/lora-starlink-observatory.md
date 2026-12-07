---
title: A LoRa/Starlink Field Observatory
subtitle: A solar-powered radio network that sends weather, soil moisture and tree sensor data out of a remote coastal preserve, almost in real time.
year: 2024
status: Deployed
featured: true
cover: /assets/img/covers/gatewaystarlink.jpg
thumb: /assets/img/cards/gatewaystarlink.jpg
role: Design, deployment and maintenance
stack: [LoRa, Starlink, MicroPython, ZephyrRTOS, Solar]
---

The Dangermond Preserve has no grid power and no cell coverage worth the
name. If you want a steady stream of data out of a field site there, you build the
infrastructure yourself.

This is that infrastructure: weather stations, soil moisture sensors and
sapflow loggers spread along a line of trees (the transect) across the hillside. Each one sends its
readings over LoRa, a long-range, low-power radio, to a gateway (a base station
on site), which passes everything on to our lab servers over Starlink.
Everything runs on solar.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/solar.jpg' | relative_url }}" alt="Solar panel powering a field node" loading="lazy">
  <figcaption>Power budget: whatever the sun provides, minus what the fog takes back.</figcaption>
</figure>

## Design constraints

LoRa was the obvious choice for the sensors: it reaches a long way, uses very
little power and copes with the terrain between stations. The catch is that it
can only send a little data at a time, so every station has to be picky about
what it actually needs to transmit instead of dumping every raw reading upstream.

The harder problems were environmental. The enclosures need to survive coastal
salt, summer heat and animals that regard a warm, dry box as an amenity. The
power has to hold out through a run of foggy days. And when one part fails, the
rest has to keep going: a station that loses its connection should keep saving
readings locally instead of losing that stretch of data entirely.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/soilmoisturesensor.jpg' | relative_url }}" alt="A soil moisture sensor installed in the field" loading="lazy">
  <figcaption>Soil moisture probe, installed and backfilled.</figcaption>
</figure>

## Maintenance is the project

Keeping the network running is miles harder than setting it up. So far that has
meant re-outfitting the site every few months after wildlife damages the
protective cages, replacing chewed cables, and sometimes carrying heavy
equipment in on foot when storm damage closes the access roads.

The network now feeds both my dissertation measurements and the
[live digital twin]({{ '/projects/dangermond-digital-twin/' | relative_url }})
(an interactive map) of the site.
