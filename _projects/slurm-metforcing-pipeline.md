---
title: slurm_metforcing_download
subtitle: An automated pipeline on a computing cluster that gathers the weather data seven water-use models need, so they can be tested against real measurements.
year: 2025
status: Maintained
cover: /assets/img/covers/hardwaretroubleshooting1.jpg
thumb: /assets/img/cards/uav-specs.jpg
role: Author and maintainer
stack: [Python, SLURM, HPC, NEON]
---

Testing seven evapotranspiration (water use) models against measurements from
NEON towers (the US National Ecological Observatory Network) means feeding each
model the weather data it runs on, in the exact format it expects, for every
site and every time period I care about. Done by hand, that's a week of tedium
and a reliable source of silent errors.

`slurm_metforcing_download` is the pipeline that replaced all that. It runs in
stages on UCSB's GRIT computing cluster (SLURM, hence the name, is the software
that schedules jobs there). It downloads the data, checks its quality, packages
it up and produces inputs for **PT-JPL**,
**PT-JPL-SM**, **STIC**, **MOD16**, **TSEB**, **SSEBop** and **GeeSEBAL**.

Running in stages matters more here than raw speed. Downloads fail, sites have
gaps, and a pipeline that can't pick up from the middle is a pipeline you'll end
up babysitting. Each stage saves its progress, so a failure costs you one stage
instead of the whole run.

A side effect of spending this much time inside SLURM is that I've become the
informal first stop for a lot of my peers when the computing cluster misbehaves
or a workflow won't cooperate. It's a role that makes me think coming to grad
school was worth it, and one I enjoy more than any scientific analysis.
