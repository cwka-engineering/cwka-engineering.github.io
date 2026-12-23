---
layout: default
title: BOM Procedures & Validation
permalink: /workflows/fabrication-engineer/bom-procedures.html
parent: Fabrication Engineer (FE)
grand_parent: Workflows
nav_order: 14
corpus_tags: [fe-release]
---

# BOM Procedures & Validation

Procedures for creating, validating, and managing Bills of Materials in Epicor.

> **Related**: [Takeoffs](/workflows/fabrication-engineer/takeoffs.html) | [Material Transmittal Log](/workflows/fabrication-engineer/material-transmittal.html) | [Job Management](/tools/epicor/job-management.html) | [Material Tag Vocabulary](/reference/reference-tables/material-tag-vocabulary.html)

## Long-Lead Material Identification
{: #long-lead-materials}

Some materials require significantly longer procurement lead times than standard sheet goods — specialty veneers, custom metals, glass, stone, solid surface, and certain hardware items. Delays in identifying these items are a frequent cause of production disruption.

**Do not wait until BOM-complete to surface long-lead concerns.** The process:

1. **Identify at scope review** — During initial project review (before modeling begins), flag any materials likely to require extended lead times. When uncertain, consult the PA or PM.
2. **Notify the PM immediately** — Alert the PM as soon as a long-lead item is identified so procurement timelines can be factored into the milestone schedule.
3. **BOM early and tell the PM** — For confirmed long-lead materials, BOM them to the job as soon as the material selection is finalized, check **Engineering Complete** on those lines, and tell the PM, even if other BOM items are still in progress. The PM marks **Ready to Purchase (RTP)**; engineers do not. Do not hold long-lead lines until BOM-complete.

> Early identification of long-lead materials is one of the most impactful contributions an engineer can make. A missed procurement window can delay fabrication across an entire scope. See also [Long-Lead Flagging](/workflows/fabrication-engineer/getting-started.html#long-lead-flagging) in Getting Started.

## BOM Template

A BOM Template is available on Box (Engineering Resources) with the standard column structure:

| Column | Description |
|--------|-------------|
| DWG Tag | Material tag from drawings (e.g., PLY01) |
| Arch Tag | Architect's designation for same material |
| Epicor Part Number | GM.XX.XXXXX format |
| Part Description | Material description |
| UOM | Unit of measure |
| Scrap% | Scrap allowance (see below) |

Separate sheets are provided for materials and finishes.

## Creating a Part in Epicor
{: #how-to-create-epicor-part}

For project-specific materials and manufactured parts:

1. Open the **Part Entry** dashboard in Epicor.
2. Set the part number, description, UOM, and class following naming conventions (see [File Naming Conventions](/reference/reference-tables/file-naming-conventions.html)).
3. For WC/MT parts, use the project-specific format (`PROJ.WC.00000` or `PROJ.MT.00000`).

Every BOM line must tie to a row in Epicor Parts — no part-on-the-fly entries.

## Requesting a Global Material Part
{: #how-to-request-global-part}

Submit a request via the [Part Requests workflow](/tools/releases-and-requests/part-requests/engineer-guide.html). Reply `@parts-bot ACCEPT` and a part number, or `@parts-bot DECLINE`. The create-part task is due in 3 days. Use the part number on the row once the request is Complete. Wait for the thread to say the part is active in both companies before counting on the NY site.

## BOM'ing a Material to a Job
{: #how-to-bom-material}

1. Open **Job Entry** in Epicor → select your job → **BOM tab**.
2. Add the material from Parts master.
3. Set the **quantity** from your takeoff.
4. Set **Rel Opr.** to the operation where the material is actually used. See [Choosing the Related Operation](#how-to-choose-related-operation).
5. Verify **Fixed QTY** is checked (except CMG jobs). See [Production Quantity & Fixed Qty](/tools/epicor/production-quantity.html).
6. Add any purchasing or job-specific note to the **end of the line's description**, such as a required board length or width. Keep the part description itself. See [Purchasing notes](#purchasing-notes).
7. Check **Loose Hardware** on anything that ships loose and is used to assemble on site, such as anchors, bolts and washers. Those parts are boxed by job for Shipping. Leave it unchecked on hardware installed in the shop.
8. **Inform the PM** when BOM'ing new materials so they can update the TRA.

> **INV-class materials (SG, SS, SL, IM):** Do **not** check Ready to Purchase or Purchase Direct on the manufacturing job for these classes. They are purchased through the project's [Inventory Job](/tools/epicor/inventory-jobs.html). A BPM will block Purchase Direct if you try.

> **Purchasing notes go in the description.**
> {: #purchasing-notes }
> Don't use the purchasing **Comments** field. An ERP automation blocks it, to keep certain material classes (most notably `GM.SL` solid lumber) from being bought directly off a regular job BOM. The PM rolls those up onto the project's [Inventory Job](/tools/epicor/inventory-jobs.html) and buys them there.

## Choosing the Related Operation
{: #how-to-choose-related-operation}

**Rel Opr.** is the production operation where the material on that row is issued. It drives two things:

- **Consumption.** When the production team marks an operation complete to move to the next one, all material BOM'd to that operation is consumed and is no longer available to later operations.
- **Purchasing need-by dates.** Each operation is scheduled on its own, generally tip to tail, so need-by dates stagger. Material left on an early operation looks due sooner than it is, and Purchasing may pay to expedite or switch vendors for nothing.

**Operation 10 is never right for material.** Every production job uses **PERR** (Production Engineering) as operation 10, so anything on it would be consumed before the shop starts.

**Operation 20 is the safest default, not automatically the right answer.** Make a good-faith effort to set the operation where each material is needed. Examples, not a complete list:

| Material | Typical operation |
|---|---|
| Sheet goods | 3-axis, 5-axis or beam saw |
| Raw metal | Metals general, laser, bending or welding |
| Hardware | Assembly, or inspection for loose hardware |
| Solid wood | Bench or shaper |

**Check the job's own operations list.** Beyond 10 = PERR, sequence numbers are not standard: operation 20 on one job can be a different operation on another.


BOM the **minimum amount of material actually required** to execute the build strategy — not the net finished-part volume, and not an inflated quantity that includes a buffer for quality risk or attic stock. See [Overage, Extras & Process Waste](/workflows/fabrication-engineer/overage-and-extras.html) for full guidance and examples.

Do not add bulk overage to BOM quantities. Overage is a PM/Purchasing decision applied at the project level on the INV job.

### Scrap Percentages

Scrap percentages applied during Auto-BOM are an approximation of **process waste** — material lost to cuts, kerfs, and nesting — and are appropriate to include. These are distinct from overage.

- **Linear materials** (edgebanding, trim): ~15%
- **Area materials** (sheet goods): ~20%

Adjust based on project specifics and nesting results.

## Verifying Your BOM
{: #how-to-verify-bom}

Cross-check your BOM against the Rhino model before release:

- **Every material tag in the Rhino model** must appear on the Epicor BOM
- **Every BOM line** must tie to a valid Epicor Parts master entry
- Each material meets any **FSC, fire-rating or moisture-resistance** requirement on the material schedule. These usually need a different part number (for example an FSC or fire-rated sheet, or moisture-resistant MDF)
- Each material must be assigned to the correct **Rel Opr.**
- Takeoff quantities follow company standards
- No bulk overage beyond takeoff amounts

## Exporting BOM for Epicor
{: #how-to-export-bom-for-epicor}

Use the Modeling Toolkit → Takeoffs → **Export**. This generates an Excel file (`bom.xlsx`, in the same folder as the open model). **Treat it as a starting point, not a finished BOM.** Before pasting:

- Copy the rows into your BOM spreadsheet and check the column order.
- Check quantities and units, including parts sold by the roll or with a length in the description.
- Add anything missing, such as manufactured parts.

### Pasting a BOM into Epicor
{: #how-to-paste-bom}

1. Open the **production** job (no `E` prefix) and go to its materials. If Epicor offers to create a new job, the job number was mistyped; answer no.
2. Personalize the grid so the column order matches your spreadsheet, and save the layout. Do this once in each company.
3. **Material sequence** numbers go in tens (10, 20, 30). Don't reuse a number that is already on the job.
4. **Delete the pasted descriptions** before pasting, so the spreadsheet doesn't overwrite the Epicor part description.
5. Choose **Paste New** to add lines. **Paste Update** overwrites the lines with matching sequence numbers.
6. Check every line: part, description, quantity and unit of measure.
7. Click **Save**. Unsaved lines are lost when the window closes.

## Post-Release BOM Changes
{: #how-to-handle-post-release-changes}

**Once a line is Ready to Purchase or purchased, don't change its quantity**, even though Epicor allows it. Add a new line with the same part number for the extra amount.

**If a part moves to a manufactured-part job after it was ordered**, set the quantity on the original job to 0 and add the part to the new job. Don't delete the original line. The [Release Diagnostic](/tools/diagnostic.html) will report the line as in the BOM but not in the model, which is expected.

When materials are added to the BOM after initial release:
- Flag changes with the **"Added Mtl"** checkbox per Epicor practice
- This distinguishes original BOM lines from additions for tracking purposes

### Increasing Quantity on a Completed Manufactured Part Job
{: #how-to-increase-mfg-part-quantity}

When a manufactured part job (WC, M, or other MFG job type) has already been **completed and closed**, you cannot simply change the quantity on the existing BOM line — the job is done and no one downstream will see the update.

If additional quantity of the same manufactured part is needed after the original job closes:

1. **Add a new BOM line** to the parent job for the additional quantity required
2. **Request a new job** with the `.1` suffix — e.g., if the original job was `1094.W.001`, the new job is `1094.W.001.1`
3. **Use the same part number** — do not create a new part
4. **Update the drawing PDF** to show the new total quantity associated with the `.1` job

> **Prevent this by planning ahead.** Coordinate with production and PE on overage quantities before the original job is released — see [Overage for Manufactured Parts](/workflows/fabrication-engineer/overage-and-extras.html#overage-manufactured-parts). Getting the quantity right the first time avoids the administrative overhead of a `.1` job.
