---
layout: default
title: Folder Structure & File Management
permalink: /reference/folder-structure.html
parent: Reference
nav_order: 2
corpus_tags: [fe-release]
---

# Folder Structure & File Management Outline

> **Related**: [FE Workflow](/workflows/fabrication-engineer/) | [PE Workflow](/workflows/production-engineer/) | [FE to PE Release](/workflows/fe-to-pe-release.html)

> **Folders carry the scope description. File names never do.** A job folder is `[PROJ.JOB]_ScopeDescription` (for example `1105.007_Maitre D Stand`). Every file inside it is named from the job number alone, plus the type or date suffix shown below, and **never the scope description**. That includes submittal PDFs: the submittal front matter flow names them `[EpicorCode]_R<n>_YYYYMMDD.pdf` (revision number and date), and the file travels with that name. We are already running into file path character limits, and a scope description repeated in both the folder name and the file name is what pushes paths over.

## Project Organization Overview

The CWK Engineering folder structure organizes all project-related files. Consistent folder structure ensures efficient file location and collaboration across the engineering team.

## Full Box Hierarchy

```
Box/
  Awarded/
    [4-digit ProjectCode]_[ProjectDescription]/
      01 Precon/
      02 Project Management/
        05_Material_Finish_Log/
      03 Engineering/
        01_INCOMING_Documents/
          00_Contract_Drawings_from_Precon/
          01_Addendum_Drawings_Post_Contract/
          02_Working_Set/
          03_Spec_Sheets/
          04_Coordination_Documents/
            _AdjacentSub_Drawings_Models/
            _Processed_Laser_Scans/
        02_WORKING_Drawings_Models/
          00_Lead_Project_Eng/
            _Shared_Display_Modes/
            _Shared_GH/
          01_FE_Models/
            [PROJ.JOB_ScopeDescription]/
            00_GS_Master_Models/
          02_CoverSheet_CommonPages/
          03_PE_Releases/
            [PROJ.JOB_ScopeDescription]/
              Fabrication_Handoff/
              Production_Files/
              Production_Drawings/
            [PROJ.M.000 or PROJ.W.000]/
              (same layout as a job release folder)
          04_EXT_Packages/
        03_OUTGOING_Submittals/
          [PROJ.JOB_ScopeDescription]/
            00_Internal_Review/
            01_Outgoing/
            02_Returned/
      04 Purchasing/
        02_Approved Part Drawings/
      05 Shipping/
```

The release form and the submittal form take a Box link to the file.

## PROJECT ROOT FOLDER

- Location: `Box/Awarded/`
- Contains all active projects

## SPECIFIC PROJECT FOLDER

**Naming Convention**:
```
[4-digit ProjectCode]_[ProjectDescription]
```
Example: `1085_Lucas Retail Expansion and Security Pavilion`

## DEPARTMENTS Folder

Contains folders for all company departments:
- 01 Sales (Precon)
- 02 Project Management
- 03 Engineering
- 04 Purchasing
- 05 Shipping

## 03 ENGINEERING Folder Structure

### 01_INCOMING_Documents

Contains all job-related documents received to date:

#### 00_Contract_Drawings_from_Precon
- Architectural drawing set from the client used for contract/bidding.
- Copies become the working set.

#### 01_Addendum_Drawings_Post_Contract
- Updated architect drawings reflecting changes to existing jobs.

#### 02_Working_Set
- Organized contract drawings used by engineers for modeling and drafting.

#### 03_Spec_Sheets
- Detailed drawings (cut sheets) of devices/components for accurate modeling and submittals.

#### 04_Coordination_Documents
- Documentation for installation coordination:
  - `_AdjacentSub_Drawings_Models/`: Floor plans, 3D models from adjacent trades.
  - `_Processed_Laser_Scans/`: Cleaned 3D laser scan files.

### 02_WORKING_Drawings_Models

Houses working drawings and models:

#### 00_Lead_Project_Eng
- `_Shared_Display_Modes/`: Project-specific display modes for consistent submittal appearance.
- `_Shared_GH/`: Shared Grasshopper scripts.

#### 01_FE_Models
- Individual job folders copied from `_PROJ.JOB_ScopeDescription` template and renamed to your job.
- **FE working file naming**: `[PROJ.JOB]_FE.3dm` — e.g., `1094.002_FE.3dm` (the scope description goes in the folder name, not the file name)
- **PE release file naming**: `[PROJ.JOB]_PE_YYYYMMDD.3dm` — e.g., `1105.007_PE_20250124.3dm`
- `00_GS_Master_Models/`: Grouped submittal master models — see [Grouped Submittal (GS)](/reference/glossary.html) in the glossary and [time-entry rules for GS jobs](/tools/time-entry.html#direct-gs-jobs).

Box keeps a version every time you save, so don't make dated copies of your working file. To go back, open the file's **Version History** in Box. Keep one `_FE.3dm` per job, and put sketches or old options in an archive folder.

#### 02_CoverSheet_CommonPages
Contains two categories of project-level assets:

**Shared Rhino Base Floorplan**: The working Rhino model file that all engineers on the project team link into their individual scope files. Set up and maintained by the Lead Engineer. Required for worksession-based clash detection and cross-scope coordination. If the project has a BIM deliverable, this file must be positioned relative to the architect's shared datum.

**Common Drawing Documents** — attached to any full project submittal or record set:
- **Cover Sheet**: Full project job index
- **General Requirements**: Finish/material tags generated via the Engineering Toolkit from the TRA log
- **Master Floorplan / Keyplan**: Per level, showing all awarded scope
- **Partition Plans**: Field dimensions, ceiling heights, blocking, electrical, load calcs if needed
- **Pre-Submittal Sets**: Scope/design intent clarification
- **Typical Details**: Interaction between adjacent scopes

This drawing set is also included with drawing packages given to the install team.

### 03_PE_Releases

Dedicated to completed work ready for production. Release contents and naming must also satisfy the [FE to PE Release](/workflows/fe-to-pe-release.html) checklist.

- The [FE to PE Release](/workflows/fe-to-pe-release.html) form creates a missing job folder from the `_PROJ.JOB_ScopeDescription` template and leaves an existing folder's name as it is.
- Inside each release folder:
  - **Fabrication_Handoff/**: the form copies the purged PE Rhino file, the shipping-components workbook from UD40, and the approved submittal drawing. A pasted PDF link is that drawing. A blank link takes a For Record PDF in `01_Outgoing`, or the newest PDF in `02_Returned`. Submitting the same release again replaces that handoff file and keeps the earlier file, with superseded and the time in its name. The shipping-components workbook already there is left alone. FE adds ancillary documents by hand — veneer takeoff drawings, hardware cut sheets, specialty fabrication references — and adds later partial files the same way. PE should not need to search outside this folder to execute the release.
  - **Production_Files/**: PE's own working files: Master Parts List, Lay-Up Summary, machine programs, optional SHOP model
  - **Production_Drawings/**: PE's own production drawings and SKs

#### Manufacturing release folders
WC and MT jobs get their own release folder directly in `03_PE_Releases`. The form creates it from the same template when it is missing, so it also has `Fabrication_Handoff`. A manufacturing release does not include a shipping-components workbook.

**MFG parts naming convention:**
- The enclosing **folder** is named using the Epicor **job number** with three trailing digits — e.g., `1130.M.005`
- The Rhino **file** within is named using the Epicor **part number** with five trailing digits — e.g., `1130.MT.00022_PE.3dm`

#### 04_EXT_Packages
One folder per External Engineering job. The tracker's flows make and fill it. See [Box Folders and File Names](/workflows/external-engineering/box-folders.html).

### 03_OUTGOING_Submittals

Three-folder submittal review workflow. See [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html).

Each job has its own subfolder (`PROJ.JOB_ScopeDescription/`) containing:

#### 00_Internal_Review
- The Submittal Approval form files the review package here: cover, title sheet, and schedules in front of the engineer's PDF.

#### 01_Outgoing
- On approval, the form copies that same file here. The PM still sends the set to the client. If the review file has markups, a comment-free export is still the PM's. Older files move to `Archive`.

#### 02_Returned
- Drawings returned by the architect with markups, to be reviewed and picked up by FE.

## 04 Purchasing: Approved Part Drawings
{: #approved-part-drawings}

Drawings for parts that are sent out to be made, such as veneer sequences, metal for an outside machine shop, or water-jet parts too large for the bed, go in `04 Purchasing/02_Approved Part Drawings`. Create the part in Epicor first and name the drawing folder by its part number.
