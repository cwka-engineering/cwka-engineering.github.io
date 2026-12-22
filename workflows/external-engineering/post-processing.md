---
layout: default
title: Post Processing and Handoff to PE
permalink: /workflows/external-engineering/post-processing.html
parent: External Engineering
grand_parent: Workflows
nav_order: 5
corpus_tags: [general, fe-release]
---

# Post Processing and Handoff to PE

> **Related**: [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [FE to PE Release](/workflows/fe-to-pe-release.html) | [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html) | [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html) | [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-12-22.*

Post Processing is the last station on an External Engineering job. On an External Engineering job the Vendor does the drafting that an internal engineer would do at Submittal, but what the Vendor returns does not fully meet our standards. Post Processing brings that output up to the point where ordinary Post-Submittal labor can begin, and then carries the job through that labor to a normal FE to PE release. It starts when the Client Submittal owner ticks **File Complete Released To Post Processing**, and it ends when **Released To PE** is ticked on the job's Post Processing row.

The job reaches **Ready for Post-Submittal** once the 3D and the field-dimension adjustment are in and reviewed. That status is the handoff: the Managing FE assigns an internal FE, schedules the Post-Submittal task for that person, and the FE takes the job from there.

## Who does it

| Who | What they do |
|---|---|
| **Managing FE** | Assigns the job's post-submittal engineer in Epicor, by capacity. The engineering schedule follows at the next calibration (Monday 12:30 and Thursday 5:30 pm Eastern), and the tracker takes the person from the schedule. The person doing it varies from job to job |
| **Client Submittal owner** | Releases the job to Post Processing, and tells the Assignee the job is released |
| **External Engineering team** | Reviews the Vendor's 3D model, collects the field dimensions, sends them to the Vendor, and reviews the adjusted model |
| **Vendor** | Returns the 3D model, then adjusts it to the field dimensions, through the Box File Request |
| **Post Processing owner** | The person the Managing FE assigned. Does the post-submittal work, the Vendor-specific steps, and the FE to PE release |
| **Project Manager (PM)** | Records the client's approval in Epicor, and answers any issue raised from this station |
| **Core PE** | Receives the release, as on any job |

The assigned FE comes from the engineering schedule. The Post Processing row shows the schedule's task (**EXT Task**) and its **Dash Engineer**, both synced. When the row has a Dash Engineer and no **Assignee**, an automation sets **Assignee** to that person, matched by name in the Engineer Users table. It never overwrites an Assignee someone set. The Managing FE therefore assigns once, in Epicor, and does not set the Assignee by hand.

## What Post Processing is

Labor on a job flows Submittal, then Post-Submittal, then Production Engineering. On an External Engineering job the Vendor replaces the internal Submittal drafting, so Post Processing sits between the Vendor's return and the usual Post-Submittal labor. Up to **Ready for Post-Submittal** it is the bringup: the 3D model and the field-dimension adjustment come in and are reviewed. After it, the assigned FE does the usual Post-Submittal work on any job, plus Vendor-specific steps.

Where the translation of the Vendor's files into a Rhino model falls (the last part of the bringup, or the first Post-Submittal labor) is not settled. This page lists it after the queue, as the work is done today.

Vendors do not work in Rhino. They return Autodesk Inventor files and flattened PDFs, filed in the job's `03_Return` folder under `04_EXT_Packages` (see [Box Folders and File Names](/workflows/external-engineering/box-folders.html)). The Vendor-specific work is translating those files into a conformant Rhino model in the job's `01_FE_Models` folder. From there the release is the same as any other: the release form and its check read the model in `01_FE_Models`, never the Vendor's returned files.

Extract the Vendor's zip files outside Box Drive, on a short local root such as `C:\EXT\<job>\`. Inventor zips go several levels deep and can pass the path length limit when extracted inside Box Drive.

## How do I take a job through Post Processing?
{: #steps}

1. **Client Submittal owner:** ticks **File Complete Released To Post Processing** on the Client Submittal row, on the client's approval alone; see [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html#release). The Post Processing row then waits for the 3D and the field-dimension adjustment, below.
2. **Managing FE:** assigns the post-submittal engineer in Epicor. The Post Processing row shows that engineer once the schedule syncs at the next calibration, and **Assignee** fills from it.
3. **Client Submittal owner:** tells the Assignee in chat that the job is released. The tracker does not tell them.
4. **Vendor:** returns the 3D model through the Box File Request. The return is filed in the job's `03_Return` folder, and the tracker sets **3D Received** on the Post Processing row, stamps **Vendor Last Return**, and comments on the row ("3D received"). No approval card is raised and there is no Send to PM for it. A 3D model that came with the drawings earlier sets **3D Received** too, and it is never cleared by a later return.
5. **External Engineering team:** reviews the 3D model and ticks **3D Reviewed**. Tick **3D Not Needed** instead when the job has no Vendor 3D (a buyout, or work the internal team does).
6. **External Engineering team:** collects the field dimensions and ticks **Field Dimensions Collected**. The Vendor does not deliver field dimensions. Tick **FDs Not Needed** instead when the job needs none.
7. **External Engineering team:** ticks **Send to Vendor** on the Post Processing row. With no round open, this first tick only opens the round folder: add the field dimensions to it, then tick **Send to Vendor** again to share it. The box unticks itself. The Vendor gets the "Field dimensions" message to adjust the 3D model, and **Vendor Last Released** is stamped.
8. **Vendor:** returns the adjusted model through the same Box File Request. It is filed in `03_Return`, **Vendor Last Return** is stamped, and the row gets a comment ("Field dimension adjustment returned"). Again, no approval card and no Send to PM.
9. **External Engineering team:** reviews the adjusted model and ticks **FD Adjustment Reviewed**. The row becomes **Ready for Post-Submittal**. A job with both **3D Not Needed** and **FDs Not Needed** queues the moment it is released.
10. **Post Processing owner:** sets the status to **File Working** when you start. There is no "file started" box, so this one status is set by hand.
11. **Post Processing owner:** builds the Rhino model from the Vendor's approved files.
   - Work in the job's folder under `01_FE_Models`. A name ending in `_FE.3dm` is the working model.
   - Model to the department standards, as for any job: [Rhino Drafting](/standards/rhino-drafting/), [Layer Organization](/standards/layer-organization/), and [Part Naming](/workflows/fabrication-engineer/part-naming.html).
   - Save the release file as `[EpicorCode]_PE_YYYYMMDD.3dm` in the same folder. See [FE to PE Release](/workflows/fe-to-pe-release.html#how-to-clean-pe-file).
12. **Post Processing owner:** does the post-submittal work, as on any job: the Epicor BOM, Engineering Complete on each material, and the shipping components. Vendors have no Epicor access, so this work is ours.
13. **Post Processing owner:** ticks **BOM Complete** on the Post Processing row when the BOM is done. This box is the tracker's own record. It does not set Epicor's BOM Complete, so set that in Epicor too.
14. **Post Processing owner:** checks the release gate milestones (below).
15. **Post Processing owner:** releases the job with the FE to PE Release form, exactly as for any job. The checklist, the folder, and the Epicor steps are on [FE to PE Release](/workflows/fe-to-pe-release.html). The form, the check, the channel post, and `@release-bot` are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).
16. **Post Processing owner:** ticks **Released To PE** on the Post Processing row.
   - The status becomes **Released to PE**, and the job reads Done in the tracker.
   - The release form does not tick this box. Tick it yourself once the job is released.

If you need the PM to answer something, raise an issue from the Post Processing row. It works the same as at every station; see [Package Prep](/workflows/external-engineering/package-prep.html). While an issue with **Hold Job** ticked is open, the row shows **Held For Issue**.

## Statuses on the Post Processing row

Once the Client Submittal is released, a job moves through these statuses in order. The tracker sets them from the boxes below; only **File Working** is set by hand.

| Status | Whose turn | What it means |
|---|---|---|
| Waiting for submittal release | Waiting | The Client Submittal is not released yet |
| Waiting for 3D | Waiting | The Vendor owes the 3D model |
| Review 3D | External Engineering team | The 3D model is in (**3D Received**) and not yet reviewed |
| Waiting for field dimensions | External Engineering team | The field dimensions are not collected yet |
| Send field dimensions | External Engineering team | **Field Dimensions Collected** is ticked and nothing has been sent to the Vendor yet |
| Waiting on vendor (field dimensions) | Waiting | The field dimensions are with the Vendor, who has not returned the adjusted model |
| Review FD adjustment | External Engineering team | The adjusted model is back and not yet reviewed |
| Ready for Post-Submittal | Managing FE, then the assigned FE | The bringup is done: the 3D and the field-dimension adjustment are done, or marked not needed. This is the handoff to the assigned FE |
| Held For Issue | PM | An open issue with **Hold Job** ticked |
| File Working | Post Processing owner | Set by hand when the work starts |
| Released to PE | Done | **Released To PE** is ticked |

**3D Not Needed** skips the two 3D statuses, and **FDs Not Needed** skips the four field-dimension statuses. A job with both queues the moment the Client Submittal is released.

## Fields for the 3D and the field dimensions
{: #fields}

All of these are on the Post Processing row.

| Field | Set by | What it says |
|---|---|---|
| **3D Received** | The tracker, from a Vendor return that holds the 3D model | The 3D model is in. Never cleared by a later return |
| **3D Reviewed** | External Engineering team | The 3D model was reviewed |
| **3D Not Needed** | External Engineering team | The job has no Vendor 3D to wait for |
| **FDs Not Needed** | External Engineering team | The job needs no field-dimension adjustment |
| **Field Dimensions Collected** | External Engineering team | The field dimensions are in hand and ready to send |
| **FD Adjustment Reviewed** | External Engineering team | The Vendor's adjusted model came back and was reviewed |
| **Send to Vendor** | External Engineering team (tick) | Sends the field dimensions to the Vendor. The box unticks itself |
| **Vendor Last Released** | The tracker | When the field dimensions were last sent |
| **Vendor Last Return** | The tracker | When the Vendor last returned files |

## Why a job may wait before it is queued
{: #vendor-work-wait}

Epicor's Approved only means the client approved the 2D drawings. The job is not ready for post processing until the Vendor's fabrication-ready 3D model is in and reviewed, and the Vendor has adjusted it to the field dimensions and the External Engineering team has reviewed that adjustment. Until then the Post Processing row shows one of the waiting or review statuses above, and in the engineering schedule the job's post-submittal shows **Vendor Work Hold**. It lifts when the row reads **Ready for Post-Submittal**.

## Release gate milestones
{: #release-gate}

The check the FE to PE Release form runs counts these job milestones as errors when they are not set. Any error holds Released in Epicor. See [When Epicor is set Released](/tools/releases-and-requests/fe-to-pe-releases.html#when-epicor-is-set-released).

| Milestone in Epicor | On an External Engineering job | Who |
|---|---|---|
| **PA Approved** | Already set. Sending the Package Prep package to the PM set PA Approved in Epicor, because the package preparer stands in for the PA on these jobs. If that write failed, a comment on the job's Package Prep row said to tick it by hand | Done at Package Prep |
| **Client Approval** (submittal status Approved, or N/A) | Set when the client approves. A Revise for Record return also ends at Approved | The PM, in Epicor |
| **Field Dimensions Received** | As on any job. It is a milestone someone else sets, not a model fix | As on any job |
| **BOM Complete** | As on any job. The tracker's **BOM Complete** box does not set it | Post Processing owner |
| **Engineering Complete** on each material | As on any job | Post Processing owner |

The model checks run as on any job. Fix the errors before you release, or the files are handed off and Released is held.

If a step does not happen as described, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).
