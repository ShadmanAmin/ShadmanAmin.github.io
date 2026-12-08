---
title: Scaling Evapotranspiration Across Thermal Scales
subtitle: How much detail about water loss from dry landscapes disappears when you blur the ground temperature map, and which of seven models notice.
year: 2025
status: Ongoing
featured: true
cover: /assets/img/covers/labworkleafwaterpotential.jpg
thumb: /assets/img/cards/3d-remodelling-tree.jpg
role: Lead author (poster), co-author (EGU talk)
stack: [Python, SLURM, NEON, Google Earth Engine]
---

Evapotranspiration (ET) is all the water that leaves the land for the air,
whether it evaporates from the soil or passes out through plant leaves. After
rainfall, it's the biggest flow of water on land, and we mostly estimate it from
the temperature of the ground surface, seen at whatever resolution the satellite
happens to offer. In drylands, where a single pixel can contain both a tree
busy giving off water and bare soil at forty degrees, that choice is not
innocent.

This part of my work asks how the patchiness in surface temperature carries
through into ET estimates as you zoom out, from drone thermal images with
centimetre-sized pixels up to the kilometre-sized pixels most models are
actually run on.

## Borrowing from computer vision

Convolution filters are a computer vision tool for picking out patterns in an image (a wavelet
decomposition is one example). My main hypothesis is that running them across
different resolutions can narrow down which spatial patterns in an ecosystem (its clusters, its parts and
how they're arranged) make the landscape so patchy. If we can then work out which ecosystem processes sit
behind those patterns and the satellite and drone products, we inch closer to understanding the actual
mechanisms: which natural processes and feedbacks drive the uncertainty in our ET estimates across scales.

## Comparing the models

To test this properly, seven ET models get checked against measurements from
towers run by NEON (the US National Ecological Observatory Network): **PT-JPL**, **PT-JPL-SM**, **STIC**, **MOD16**, **TSEB**, **SSEBop** and
**GeeSEBAL**. Each makes different assumptions about how surface temperature
relates to water stress, so each falls apart differently as the pixels get bigger.

Gathering the weather data those models need as input turned into a project
of its own; see
[the weather data pipeline]({{ '/projects/slurm-metforcing-pipeline/' | relative_url }}).

## The maths behind it

Why does blurring the ground temperature bias ET at all, and how much of
the lost detail could a finer greenness map ever put back? I worked the
answer out from the energy balance up, in terms of sub-pixel variance,
covariance and information (bits), on a separate page:
[Information Theoretic Breakdown of Error Sources]({{ '/research/information-theoretic-error-sources/' | relative_url }}).

## Where it has been presented

- Caylor, K., **Amin, S.**, Morgan, B., Trugman, A. (2025). *Capturing
  Fine-Scale Variability in Dryland Evapotranspiration Through Multi-Scale
  Thermal Image Analysis.* EGU General Assembly, Vienna. EGU25-16088.
- **Amin, S.**, Morgan, B.E., Trugman, A.T., Caylor, K.K. (2024). *Scaling
  Evapotranspiration: Impact of Land Surface Temperature Variance Across
  Ecosystems.* AGU Fall Meeting, Washington, D.C. H33I-1037.
