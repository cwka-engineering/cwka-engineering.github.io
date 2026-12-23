---
layout: default
title: Shop Capabilities
permalink: /reference/shop-capabilities.html
parent: Reference
nav_order: 9
corpus_tags: [fe-release, fe-submittal]
---

# Shop Capabilities

What the Colorado and Albany shops can make, and what that means for how you model. This is a guide for design decisions, not a machine specification. For site-specific questions, ask the Project Advisor (PA) or a Production Engineer (PE).

> **Related**: [Construction Standards](/reference/construction-standards/) | [Sheet Sizes](/reference/reference-tables/sheet-sizes.html) | [CNC Drill Sizes](/reference/reference-tables/cnc-drill-sizes.html) | [FE to PE Release](/workflows/fe-to-pe-release.html)

## What each shop has
{: #what-each-shop-has}

Both shops do millwork, metal and finishing.

| Capability | Colorado | Albany |
|---|---|---|
| 3-axis CNC (at least two) | Yes | Yes |
| 5-axis CNC | **Yes** | No |
| CNC beam saw | Yes | Yes |
| Moulder, planer and sanding heads | Yes | Yes |
| Vacuum bags and laminating presses | Yes, higher volume | Yes |
| Panel finishing machine | Yes | Yes |
| Water jet | Yes | Yes |
| Metal laser | No: water jet, or sent to a nearby vendor | **Yes** |
| Press brake | No: sent out | **Yes** |
| MIG welding robot | No | **Yes**, for repetitive parts |
| Powder coating | Sent to a nearby vendor | **In-house oven** |
| Upholstery | A nearby upholsterer works in the shop | **In-house team** |

The Albany metal shop is the larger of the two. Colorado still handles nearly any metal work.

## Designing for the machines
{: #designing-for-the-machines}

### Prefer 3-axis to 5-axis

There is one 5-axis machine, in Colorado. It runs slower than a 3-axis machine and can be booked up. Some geometry can only be cut on it, but where a part can be designed for 3-axis, design it that way.

### Model for a 1/2" router bit

Colorado's default bit is 1/2" and Albany's is 3/8". Model for 1/2" and the part works at either shop. Don't model interior radii; use the [corner clearance standard](/standards/layer-organization/modeling-techniques.html#corner-clearance).

### The beam saw cuts rectangles only

A plain rectangle with no drilling, pockets or shaped edges goes to the beam saw, and PE makes the cut list. Anything more goes to a CNC.

### Laser and water jet

Don't make a hole smaller across than the material is thick. Albany's water jet takes overflow when the laser is full, depending on the edge quality and finish needed. Check tooling on the [release checklist](/workflows/fe-to-pe-release.html#pre-release-checklist) and the [nesting clearances](/reference/reference-tables/sheet-sizes.html).

Water-jet parts too large for our beds are sent out, with a drawing in [Approved Part Drawings](/reference/folder-structure.html#approved-part-drawings).

### Sheet metal

Only Albany bends sheet metal. The press brake takes bends up to 120" long at up to 112.4 tons. See [Sheet Metal and Press Brake](/reference/sheet-metal.html) before designing a bent part.

### Laminating

A dozen or so panels can be laid up in-house. For 50 or more, we usually buy the material already laminated. Colorado has the greater laminating capacity.

### Size and weight

Think about how a part will be moved and worked on in the shop. A tall or heavy assembly, such as a large column with embedded steel, is hard to handle. Raise it with the PA early if it can be split or lightened.

## Bed sizes
{: #bed-sizes}

| Machine | Bed |
|---|---|
| Albany CNC | 5' × 12' |
| Metal laser (Albany) | 5' × 10' |
| Press brake (Albany) | 120" bend length, 29-3/4" flange depth |

Not the whole sheet is nestable: keep the [perimeter clearance](/reference/reference-tables/sheet-sizes.html). Confirm any other limit with PE before you rely on it.
