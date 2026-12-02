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

*Current as of 2026-12-02.*

Post Processing is the last station on an External Engineering job. It turns the Vendor's approved deliverables into a job core PE can take: a conformant Rhino model, a complete BOM, and a normal FE to PE release. It starts when the Client Submittal owner ticks **File Complete Released To Post Processing**, and it ends when **Released To PE** is ticked on the job's Post Processing row.

## Who does it

| Who | What they do |
|---|---|
| **Managing FE** | Assigns the job's post-submittal task on the engineering schedule, by capacity, and sets the same person as **Assignee** on the job's Post Processing row. The person doing it varies from job to job |
| **Client Submittal owner** | Releases the job to Post Processing, and tells the Assignee the job is ready |
| **Post Processing owner** | The person the Managing FE assigned. Does the post-submittal work, the Vendor-specific steps, and the FE to PE release |
| **Project Manager (PM)** | Records the client's approval in Epicor, and answers any issue raised from this station |
| **Core PE** | Receives the release, as on any job |

The Post Processing row's **Assignee** in the External Engineering Tracker is not linked to the engineering schedule, so the Managing FE sets both: the task on the schedule, and the Assignee on the row.

## What Post Processing is

It is the usual post-submittal work on any job, plus Vendor-specific steps.

Vendors do not work in Rhino. They return Autodesk Inventor files and flattened PDFs, filed in the job's `03_Return` folder under `04_EXT_Packages` (see [Box Folders and File Names](/workflows/external-engineering/box-folders.html)). The Vendor-specific work is translating those files into a conformant Rhino model in the job's `01_FE_Models` folder. From there the release is the same as any other: the release form and its check read the model in `01_FE_Models`, never the Vendor's returned files.

Extract the Vendor's zip files outside Box Drive, on a short local root such as `C:\EXT\<job>\`. Inventor zips go several levels deep and can pass the path length limit when extracted inside Box Drive.

## How do I take a job through Post Processing?
{: #steps}

1. **Client Submittal owner:** ticks **File Complete Released To Post Processing** on the Client Submittal row. The Post Processing row becomes **Queue for post processing**. A job is not released while the Vendor still owes the 3D model or the field dimensions; see [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html#release).
2. **Managing FE:** sets the **Assignee** on the job's Post Processing row to the engineer scheduled for the post-submittal task, if it is not already set.
3. **Client Submittal owner:** tells the Assignee in chat that the job is ready. The tracker does not tell them.
4. **Post Processing owner:** sets the status to **File Working** when you start. There is no "file started" box, so this one status is set by hand.
5. **Post Processing owner:** builds the Rhino model from the Vendor's approved files.
   - Work in the job's folder under `01_FE_Models`. A name ending in `_FE.3dm` is the working model.
   - Model to the department standards, as for any job: [Rhino Drafting](/standards/rhino-drafting/), [Layer Organization](/standards/layer-organization/), and [Part Naming](/workflows/fabrication-engineer/part-naming.html).
   - Save the release file as `[EpicorCode]_PE_YYYYMMDD.3dm` in the same folder. See [FE to PE Release](/workflows/fe-to-pe-release.html#how-to-clean-pe-file).
6. **Post Processing owner:** does the post-submittal work, as on any job: the Epicor BOM, Engineering Complete on each material, and the shipping components. Vendors have no Epicor access, so this work is ours.
7. **Post Processing owner:** ticks **BOM Complete** on the Post Processing row when the BOM is done. This box is the tracker's own record. It does not set Epicor's BOM Complete, so set that in Epicor too.
8. **Post Processing owner:** checks the release gate milestones (below).
9. **Post Processing owner:** releases the job with the FE to PE Release form, exactly as for any job. The checklist, the folder, and the Epicor steps are on [FE to PE Release](/workflows/fe-to-pe-release.html). The form, the check, the channel post, and `@release-bot` are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).
10. **Post Processing owner:** ticks **Released To PE** on the Post Processing row.
   - The status becomes **Released to PE**, and the job reads Done in the tracker.
   - The release form does not tick this box. Tick it yourself once the job is released.

If you need the PM to answer something, raise an issue from the Post Processing row. It works the same as at every station; see [Package Prep](/workflows/external-engineering/package-prep.html). While an issue with **Hold Job** ticked is open, the row shows **Held For Issue**.

## Statuses on the Post Processing row

| Status | Whose turn | What it means |
|---|---|---|
| Waiting for submittal release | Waiting | The Client Submittal is not released yet |
| Queue for post processing | Post Processing owner | The Client Submittal is **Released to post processing** |
| Held For Issue | PM | An open issue with **Hold Job** ticked |
| File Working | Post Processing owner | Set by hand when the work starts |
| Released to PE | Done | **Released To PE** is ticked |

## Why a job may wait before Post Processing
{: #vendor-work-wait}

Epicor's Approved only means the client approved the 2D drawings. The Vendor may still owe a fabrication-ready 3D model and the field dimensions. Until the Client Submittal owner has them and releases the job, the Post Processing row stays at **Waiting for submittal release**, and in the engineering schedule the job's post-submittal shows **Vendor Work Hold**. See [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html#approved).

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
