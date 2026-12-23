---
layout: default
title: Sheet Metal and Press Brake
permalink: /reference/sheet-metal.html
parent: Reference
nav_order: 10
corpus_tags: [fe-release, fe-submittal]
---

# Sheet Metal and Press Brake

How to design a bent part for the Albany press brake (Amada HFE M2), from tooling to flat pattern.

> **Related**: [Shop Capabilities](/reference/shop-capabilities.html) | [Manufactured Parts Jobs](/tools/epicor/manufactured-parts-jobs.html) | [FE to PE Release](/workflows/fe-to-pe-release.html)

Only Albany bends sheet metal, so Colorado parts that need it are released as manufactured part jobs to the Albany shop.

**Before release, you own** the correct inside radius in the model, the punch and die choice, and an accurate flat pattern. PE can help with all of it. Ask early, while you are still modeling.

## Machine limits
{: #machine-limits}

| Limit | Value |
|---|---|
| Maximum press force | 112.4 tons |
| Maximum bend length | 120" |
| Maximum flange depth | 29-3/4" |

For a long or thick bend, check the force: take the tons per foot for your die and thickness from the air bending force chart, and multiply by the bend length in feet. The chart is for mild steel; stainless needs considerably more force.

## Tooling by thickness
{: #tooling-by-thickness}

The die's V opening sets the inside radius, not the punch. Start with these combinations:

| Thickness | Punch | Die | Minimum flange | Inside radius |
|---|---|---|---|---|
| 20 ga or 1/32" | 408 | 88° V12 | 0.331" | 0.079" |
| 16 ga or 1/16" | 408 | 88° V12 | 0.331" | 0.079" |
| 11 ga or 1/8" | 408 | 88° V20 | 0.567" | 0.131" |
| 7 ga or 3/16" | 300 | 85° V50 | 1.476" | 0.328" |
| 1/4" | 300 | 85° V50 | 1.476" | 0.328" |

If you need a tighter radius or a shorter flange, check the force chart for other options, then confirm with the PA or the metal department lead before using them.

An 88° die is what we use for 90° bends; the extra allows for springback. A sharper bend needs a different die, so ask first.

Bends close together, or three or more curling the same way, can collide with the machine. Have the metal team check the profile.

## Flat patterns
{: #flat-patterns}

The part grows as it bends. We correct for that with a **bend deduction**: add the outside-to-outside flange lengths, then subtract one deduction for each bend.

The bend deduction tables for hot rolled steel (also used for cold rolled), stainless and aluminum are in:

`C:\BoxSync\Box\Projects\DFW CWKA Internal\_TRAINING\DFW\Amada Bending\`

The values come from test bends on our machine. The same folder has the force chart.

**The angle in the tables is the angle bent up from flat**, not the angle left between the flanges. A bend up of 80° leaves 100° inside: look up 80°.

**Example:** an L-shaped part in 11 ga hot rolled steel, with 1.25" and 1" flanges.

1. The tooling table gives an 88° V20 die and a 0.131" inside radius. Model that radius.
2. The hot rolled table gives a 0.21" deduction for a 90° bend.
3. Flat length: 1.25" + 1" − 0.21" = **2.04"**.

Writing the sum as a note in your Rhino file lets you and PE check it.

### Cutouts near a bend
{: #cutouts-near-a-bend}

Keep slots and holes at least one inside radius beyond where the bend ends. Closer than that, they distort, flare and need grinding.

### Corners on pans
{: #pan-corners}

Where two bent flanges meet at a corner that will be welded:

- Leave a 0.005" diagonal gap between the inside edges of the flanges (0.0035" in X and in Y). This is the "bird mouth" the metal team fills and rounds over.
- Flange length = overall dimension − 2 × material thickness − 2 × 0.0035".
- Add a circular relief where the flanges meet in the flat pattern, with a radius equal to the bend's inside radius.

## What the part drawing needs
{: #part-drawing}

- A cross-section for every bend profile, with outside-to-outside flange lengths measured to the sharp corner where the faces would meet
- Every bend angle and inside radius
- Material, thickness, punch and die
- The flat pattern with its unfolded length
- An axonometric view, so the operator can tell which way up and which way round the part goes

## When a bend isn't in the tables
{: #new-bends}

For a new material, thickness, die or angle, ask the metal department lead in the Teams **Production → General** channel for the unfold lengths from the machine. Ask for 60°, 90°, 100°, 120° and 135° so the tables gain a full set. This has to be settled before the job can be released to PE.
