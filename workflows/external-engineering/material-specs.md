---
layout: default
title: Material Specs for Vendors
permalink: /workflows/external-engineering/material-specs.html
parent: External Engineering
grand_parent: Workflows
nav_order: 8
corpus_tags: [general]
---

# Material Specs for Vendors

> **Related**: [Package Prep](/workflows/external-engineering/package-prep.html) | [Material Transmittal Log (TRA)](/workflows/fabrication-engineer/material-transmittal.html) | [Material Tag Vocabulary](/reference/reference-tables/material-tag-vocabulary.html) | [Cover Sheet & Common Pages](/standards/rhino-drafting/cover-sheet-common-pages.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html)

*Current as of 2026-11-28.*

**On an External Engineering job, material specs must be complete at package handoff.** On an internal job the PM gathers material specs as they can, and engineers look up the rest in Epicor and the toolkit as they model. Vendors have no Epicor or toolkit access. They work only from the material schedule in the package. Whatever the schedule leaves out, the Vendor cannot find.

That work defaults to the **Package Prep owner**. There is generally no Lead Engineer on these jobs to close gaps later.

---

## Who owns each step

| Who | Material work |
|---|---|
| **Package Prep owner** | Does the material work a PM does as they can on an internal job: identifies every material, finish, veneer, and hardware item in the scope, sets up the tags, maps the ARCH tags, and keeps the Material Transmittal Log current. Raises an issue for any spec only the PM can supply. Puts the complete material schedule in the package before **Send to PM** |
| **Project Manager (PM)** | Answers spec issues. Approves the package, schedule included |
| **Client Submittal owner** | Takes over the follow-up once the job has left Package Prep: issues, material questions from the Vendor, and spec changes |
| **Post Processing owner** | Builds the Epicor BOM in Post Processing, as on any job. See [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) |

---

## Tags and Epicor parts

Three labels describe one material. The Vendor's schedule carries the first two.

| Label | What it is | Who sets it |
|---|---|---|
| **CWK tag** | The project's tag for the material, such as `MDF01` or `FN02`. The format and families are on [Material Tag Vocabulary](/reference/reference-tables/material-tag-vocabulary.html) | On these jobs, the Package Prep owner |
| **ARCH tag** | The architect's tag for the same material. G00 prints it beside the CWK tag | On these jobs, the Package Prep owner maps ARCH tags to CWK tags in the Material Transmittal Log |
| **Epicor part number** | The purchasable part, such as `GM.SG.#####`. See [Part Management](/tools/epicor/part-management.html) | Parts are found or requested as on any job. A new global part goes through [Part Requests](/tools/releases-and-requests/part-requests/engineer-guide.html) |

The Material Transmittal Log holds specs per tag. It holds no part numbers. One tag can map to several Epicor parts, and the job's BOM is where each part is tied to the job. Vendors never see the parts. They see the tags and the specs on the schedule.

Hardware is the exception on the drawing set. G00 has no hardware tag table: hardware appears on the BOM table as `GM.HW.#####` part numbers. The Vendor's schedule describes the hardware and leaves the part numbers to the BOM. See [Hardware Tags](/workflows/fabrication-engineer/material-transmittal.html#hardware-tags).

---

## What a complete material schedule contains
{: #schedule-contents}

One row per tag the scope uses: general materials, finishes, veneer and solid wood, and hardware.

| Column | What to give |
|---|---|
| **CWK tag** | The project's tag |
| **ARCH tag** | The architect's tag, from the Material Transmittal Log |
| **Description** | Everything the Vendor needs to draw it and call it out: species and cut, brand and color, paint code, stain, sheen, thickness, sheet size |
| **Properties** | FSC certification, fire rating, moisture resistance, and emissions, as G00 carries them |
| **Veneer and solid wood** | Species, cut, match, and sequence |
| **Thickness to model** | The actual thickness, not the nominal one, and any sheet-size limit. Vendors cannot see Epicor's dimension fields. See [Actual Material Thicknesses](/reference/reference-tables/actual-material-thicknesses.html) |
| **Lay-ups** | Any pre-laminated lay-up codes in the scope. See [Lay-up Formulas](/reference/reference-tables/lay-up-formulas.html) |
| **Hardware** | A description of each hardware item, with whatever drives the model: type, size, clearances. No part number. Part numbers go on the BOM in Post Processing |

Include the first finish tag even when nothing is finished (`FN00`), as the log does.

Material submittal status and transmittal numbers stay off the schedule. They are the PM's internal tracking and do not print on G00 either.

Nothing stops **Send to PM** on a blank or "TBD" row. Covering the gaps is the Package Prep owner's job: raise an issue for anything missing before the package goes out, and tick **Hold Job** when the package cannot be built without the answer.

---

## How do I complete the specs before handoff?
{: #how-to-complete-specs}

1. **Package Prep owner:** during scoping, list every material, finish, veneer, and hardware item the scope uses.
2. **Package Prep owner:** check each one against the project's [Material Transmittal Log](/workflows/fabrication-engineer/material-transmittal.html): the tag, the ARCH tag, the description, and the property fields.
3. **Package Prep owner:** raise an issue for anything missing or unclear. See [How do I raise an issue for the PM?](/workflows/external-engineering/package-prep.html#how-to-raise-an-issue) Tick **Hold Job** when the package cannot be built without the answer.
4. **PM:** answers in the issue's thread.
5. **Package Prep owner:** enters the answer in the Material Transmittal Log.
6. **Package Prep owner:** flag long-lead materials to the PM as soon as they are known. See [Long-Lead Material Identification](/workflows/fabrication-engineer/bom-procedures.html#long-lead-materials).
7. **Package Prep owner:** build the material schedule into the package in the package folder (`01_Initial`, or `01_Working` on an older job). See [How do I build the package?](/workflows/external-engineering/package-prep.html#how-to-build-package)
8. **Package Prep owner:** tick **Send to PM**. The PM's package review covers the schedule. The package the PM approves is the package the Vendor receives.

The tracker's **Projects** table has a **Material Schedule Assignment** field and a **Material Schedule Complete** box. Material Schedule Complete is meant to show that every applicable material tag exists for the project. Nothing in the process blocks a send on it.

---

## The G00 cover sheet and the BOM
{: #g00-and-bom}

Vendors do not work in Rhino and cannot run the Drafting Toolkit, so they cannot publish G00.

When the drawings are sent to the PM, the cover, title sheet, and schedules are put in front of the Vendor's PDF automatically, the same way as on any submittal. They are built from Epicor on the day of the send:

- the material, finish, and veneer and solid wood tables come from the Material Transmittal Log as it stands;
- the BOM table comes from the job's Epicor BOM as it stands.

See [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html) and [Cover Sheet & Common Pages](/standards/rhino-drafting/cover-sheet-common-pages.html).

So the log has to be current before every **Send to PM**, not only before the package. A tag on a drawing that is not in the log, or an empty log or BOM, shows as a warning in the drawing check. It does not stop the send.

The Epicor BOM is built in Post Processing. Before that, the BOM table on G00 shows whatever the job's BOM holds at the time of the send.

---

## The Material Transmittal Log on these jobs
{: #transmittal-log}

External Engineering jobs use the project's Material Transmittal Log like any other job. How it works is on [Material Transmittal Log (TRA)](/workflows/fabrication-engineer/material-transmittal.html). In short:

- Each project has one TRA job, `<project>.TRA`, made at project outset.
- It has four sections: finish tags, veneer and solid wood tags, general material tags, and hardware tags.
- The first entry is always a finish tag.
- On an internal job the PM maintains it. On these jobs the Package Prep owner keeps it current, and the Client Submittal owner once the job has left Package Prep. A batch of rows can be edited in Excel and pasted back.

The finish, veneer and solid wood, and general material tags are what G00 prints. The hardware tags section is the PM's tracking. It does not print on the drawings.

The Material Transmittal Log is being replaced by an Airtable version. Until that is in place, the Epicor log is the one to keep current.

---

## What happens when a spec changes after handoff
{: #spec-changes}

Once the job has left Package Prep, the Client Submittal owner handles a spec change, from whichever station the job is in.

1. **Client Submittal owner:** raise an issue for the PM. It works the same at every station. See [Package Prep](/workflows/external-engineering/package-prep.html#how-to-raise-an-issue).
2. **PM:** answers in the issue's thread.
3. **Client Submittal owner:** enter the answer in the Material Transmittal Log, update the material schedule and put it in the round folder that goes to the Vendor next, then tick **Send to Vendor**. The Vendor works from the new schedule in that round.
   - If a round is already open and the Vendor has not returned it yet, put the updated schedule in that open round folder and tick **Send to Vendor** again. The same folder is shared again and the Vendor's thread gets the post again.
   - Otherwise the schedule goes with the next round. How rounds open is on [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html#how-to-review) and [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html#how-a-client-return-branches).
4. **Client Submittal owner:** check that the log is current before the next **Send to PM**, because G00 prints the log as it stands that day.

A question from the Vendor about a material is not an issue. Answer it in the Vendor's thread, as on [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html#vendor-questions). If the answer needs the PM, raise an issue.
