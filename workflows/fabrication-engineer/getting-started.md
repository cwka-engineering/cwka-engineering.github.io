---
layout: default
title: Getting Started
permalink: /workflows/fabrication-engineer/getting-started.html
nav_order: 1
parent: Fabrication Engineer (FE)
grand_parent: Workflows
---

# Getting Started

> **Related**: [Epicor Interaction](/workflows/fabrication-engineer/epicor-interaction.html) | [Engineering Toolkit](/workflows/fabrication-engineer/toolkit/)

## Finding Assignments
{: #how-to-find-assignments}

- Access the Epicor Submittal Dashboard via The CW site. See [Epicor Dashboards](/tools/epicor/dashboards.html#submittal-dashboard) for details.
- Filter by your name to view submittal/post-submittal tasks not yet released to PE.
- Understand job types (see [Glossary](/reference/glossary.html#job-types)):
  - **Engineering Jobs**: [^transcript-getting-started] Start with "E", match 1:1 with production jobs (e.g., E1094.009 corresponds with production job 1094.009). Exception: group submittals (1 submittal document feeds multiple production jobs) and engineering bucket jobs.
  - **Bucket Jobs**: [^transcript-getting-started] Project-wide tasks like design, coordination, meetings, BIM. Format: PROJ.ENG. When clocking into bucket job, select from operations: Design, Engineering, Fabrication Engineering, Lead Coordination, Project Meetings, BIM Coordination.

## Verifying Scope
{: #how-to-verify-scope}

- **Working Set Location**: [^transcript-file-structure] Working set is in `01_INCOMING_Documents > 02_Working_Set`. This contains organized contract drawings used by engineers.
- **Verify Job Number**: [^transcript-file-structure] Open the working set in Bluebeam. Use the annotations panel (blue box with three lines) to search by job number. Jump to the relevant page and confirm what's included in the scope.
- **Confirm Assignment**: After confirming scope in drawings, verify in Epicor that the submittal is assigned to you.

## Understanding the Project Schedule
{: #understanding-project-schedule}

Before diving into engineering work, orient yourself to the project's time constraints.

### PM Milestone Schedule

The PM maintains a **Milestone Schedule** for each project — a living document tracking key dates including:
- Submittal submission and approval deadlines
- Material long-lead procurement cutoffs
- Production start and fabrication completion targets
- Truck/ship dates

The PM owns and updates this schedule. Engineering submittals and deliverables should be planned to support these milestones — particularly submittal deadlines, which must be met to allow sufficient time for client review cycles before production is scheduled to begin.

Request a copy of the milestone schedule from the PM at project kickoff. If one doesn't exist yet, ask when it will be ready and factor it into your planning with the Lead Engineer.

### Epicor Dual Job Structure & Backscheduling

Every production job has a corresponding **engineering job** (prefixed with `E`). Epicor backschedules production jobs from the truck ship date — operations are scheduled in reverse from when the job must ship. Engineering jobs are scheduled to feed this production start.

This means:
- **Your engineering job has a ship date** — it's the date PE needs to start, not the date the product ships to the customer.
- **Submittal approval must happen early enough** to allow time for long-lead procurement and production scheduling to proceed.
- The Master Scheduler coordinates production job scheduling. The Managing Fabrication Engineer owns FE load balancing and staff assignment; the Senior Director of Business Operations, who leads the Project Management department, coordinates the PM side.

Check with your PM or Lead Engineer to confirm when your engineering deliverables (BOM-complete, PE release) are needed relative to the production schedule.

### Long-Lead Materials — Early Flagging
{: #long-lead-flagging}

Some materials require significantly more procurement lead time than standard sheet goods or hardware — specialty veneers, custom metal fabrications, glass, stone, specialty solid surface, etc. Delays in identifying and ordering these items are a common source of production disruption.

**Responsibilities at project outset:**

1. **Identify potential long-lead items** during your initial scope review — even before modeling begins. Consult with the PA if you're uncertain about lead times.
2. **Flag to PM immediately** — Do not wait until BOM-complete to surface long-lead concerns. The PM needs this information early to initiate procurement and adjust the milestone schedule if needed.
3. **BOM as early as possible** — For confirmed long-lead materials, BOM them to the job as soon as the material selection is confirmed, check **Engineering Complete** on those lines, and tell the PM, even if other BOM items are still in progress. The PM marks **Ready to Purchase (RTP)**; engineers do not.

> Early flagging of long-lead materials is one of the highest-value contributions an engineer can make on a complex project. A missed procurement window can delay an entire production run.

## How do I handle field dimensions?
{: #how-to-handle-field-dimensions}

1. **Review them as soon as they arrive** from the PM. Compare them with your model and the approved drawings.
2. **Flag problems to the PM right away**: anything that needs clarification, a re-dimension, a redesign, or an [RFI](/workflows/fabrication-engineer/submittal-review.html#rfis).
3. **Work them into the model** before release, replacing the `HOLD TO VIF` assumptions they answer.
4. **Plan time for it** when you estimate your release date.

## PA Working Session — Required Before Work Begins
{: #how-to-schedule-pa-session}

Before doing any substantive modeling or drafting, every engineer must:

1. **Review the scope** — Study the contract drawings, specifications, and any preconstruction build strategy notes
2. **Formulate questions** — Write down questions and observations about the elements in scope
3. **Schedule a PA working session** — Request a kickoff session with the assigned Project Advisor

> **Do not begin modeling ahead of PA input.** The PA has often been engaged with the scope since the bid phase. That context must be transferred before work begins. Skipping or deferring this session is a common source of rework and misaligned details downstream.

The session is where the Project Advisor reviews build strategy. Hold it at assignment, before modeling. The sign-off is **PA Approved**, checked before release to PE. Later, on the submittal card, the Project Advisor and then the PM approve the shop drawings, once each package is filed and ready to send.

See [Lead Engineer Responsibilities](/onboarding/lead-engineer.html#pa-working-session--mandatory-kickoff) for how this fits into the broader project structure.

## How do I hand off a scope to another engineer?
{: #how-to-hand-off-a-scope}

The goal is one engineer from submittal through post-submittal, but scopes do move when approvals stall or workloads shift. If you are handing one off:

1. Get on a call with the engineer taking over.
2. Cover the state of the **BOM**, the **model** and **redline pickup**.
3. Tell them what is only in your head: open questions, decisions made with the PA or PM, and what you were about to do next.
4. Stay available for questions once they get into it.

## Who creates the project folder on Box?
{: #how-to-set-up-project-folder}

Not the engineer. At project kickoff, the IT/ERP Administrator creates the project folder under `Box/Awarded/`, along with the project's Teams team and channels. It should already exist when you are assigned; if it doesn't, ask the IT/ERP Administrator. You only create your own [job folder](#how-to-set-up-job-folder). See [Folder Structure](/reference/folder-structure.html) for the full hierarchy.

## How do I set up a new FE job folder?
{: #how-to-set-up-job-folder}

Navigate to `01_FE_Models/`. Copy the `_PROJ.JOB_ScopeDescription` template. Rename to your job (e.g., `1094.002_CashWrap`). The folder name carries the scope description; the files you save in it never do (they use the job number only, e.g. `1094.002_FE.3dm`).

## How do I create a new Rhino file from the template?
{: #how-to-create-rhino-file}

1. Open the latest template from `DFWCWKA internal > templates`. This file is locked — do not modify it directly.[^transcript-rhino8-kickoff-i]
2. **Save As** to your job folder with correct naming: `PROJ.JOB_FE.3dm`
3. See [Layout Structure — Sheet size](/standards/rhino-drafting/layout-structure.html#sheet-size-and-template) for template selection guidance.

## How do I import the working set plan into my Rhino model?
{: #how-to-import-working-set}

**Insert → Linked → Layer Style: Active → Block Instance**. Disable rotation/scale/insertion point prompts to maintain coordinate system alignment. The working set lives on the `01_CWKA-PRECON::IN-2D` layer.

## How do I link the shared project base floorplan?
{: #how-to-link-base-floorplan}

On any multi-engineer project, the Lead Engineer will have placed a shared Rhino base floorplan in `03 Engineering/02_WORKING_Drawings_Models/02_CoverSheet_CommonPages/`. Every engineer on the project must link this file into their working model — do not create an independent floor plan from scratch.

Link it the same way as the working set: **Insert → Linked → Layer Style: Active → Block Instance**, maintaining coordinate alignment. This ensures all scope models can be combined in a Rhino worksession for clash detection at any time without additional setup.

If you cannot locate the shared base file, contact the Lead Engineer before proceeding.

## Next Steps

- Continue to [Epicor Interaction](/workflows/fabrication-engineer/epicor-interaction.html) to learn about updating job status
- Or jump to [Engineering Toolkit Setup](/workflows/fabrication-engineer/toolkit/) to begin modeling

## See Also

- [Submittal Dashboard](/tools/epicor/dashboards.html#submittal-dashboard) - Finding your assignments
- [Folder Structure](/reference/folder-structure.html) - File organization standards
- [Glossary](/reference/glossary.html) - Term definitions

## Footnotes

[^transcript-getting-started]: Source: [Training Video — "Getting Started"](https://digifabshop.sharepoint.com/:v:/s/Engineering/IQCEUKEug6xQT5MbOuegC5FTATe0eReTEDki0eO7FDWTDYg?e=G0GMA1)
[^transcript-file-structure]: Source: [Training Video — "File Structure"](https://digifabshop.sharepoint.com/:v:/s/Engineering/IQBUn2u-blEnTr4mUoVDQp-0AR23c8QP3lYzOSlGNd5sk1k?e=9FGhWb)
[^transcript-rhino8-kickoff-i]: Source: [Training Video — "Rhino 8 Kickoff Pt I"](https://digifabshop.sharepoint.com/:v:/s/Engineering/IQClvTAp_DlXSImI44GZjhPoAUjkAO2ROrfgSxu2Sy_oyQc?e=vWqkSZ)
