---
title: A Modular Drone Datalogger
subtitle: A swappable sensor package that rides on a drone and measures wind, sunlight and heat, temperature, humidity and images in the air above the trees.
year: 2025
status: Testing version in use
featured: true
cover: /assets/img/covers/droneflying1.jpg
thumb: /assets/img/cards/thermalcameradronefitting1.jpg
role: Hardware design, firmware, debugging
stack: [KiCAD, ZephyrRTOS, MicroPython, DJI M600 Pro]
---

To profile the lowest layer of the atmosphere above a canopy (the boundary
layer), meaning how the air changes as you go up, you have to measure several
things at once, from something that's moving, often enough to be useful.
Nothing off the shelf did what I needed, so this one is modular by design:
sensor boards can be swapped in and out depending on the flight.

Right now it records wind speed and direction, incoming sunlight and heat
(shortwave and longwave radiation), thermal and multispectral images, air
temperature and relative humidity.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/thermalcameragimbalfitting.jpg' | relative_url }}" alt="Fitting a thermal camera to a drone gimbal" loading="lazy">
  <figcaption>Fitting the thermal camera to the gimbal (the drone's stabilising mount), a surprisingly large fraction of the project.</figcaption>
</figure>

## The debugging story

Two problems ate most of the development time, both on the breakout board
(a small circuit board) that carries the temperature and humidity sensor.

The first was **variable gain offsets**: readings that agreed with each other
but drifted away from a reference instrument, and the drift came from the part
of the circuit that amplifies the signal, not from the sensor itself. The second
was **voltage ripple**, a small wobble riding on the power supply, which showed
up as noise that looked convincingly like real structure in the atmosphere.
That's the most dangerous kind of error, because you can publish it.

Both got solved on the bench with an oscilloscope before they ever reached a
flight dataset. A testing version is flying now, but I'm still working on the
final one. It has to meet every single tolerance threshold before we use its
data for analysis.

<figure class="figure-wide">
  <img src="{{ '/assets/img/cards/pcbtroubleshooting.jpg' | relative_url }}" alt="Troubleshooting a custom PCB on the bench" loading="lazy">
  <figcaption>Average day of debugging.</figcaption>
</figure>
