---
layout: default
title: FE to PE Release Procedure
permalink: /workflows/fe-to-pe-release.html
parent: Workflows
nav_order: 3
corpus_tags: [fe-release]
---

# FE to PE Release

> **Related**: [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html) | [Project Delivery — Phase 3](/onboarding/project-delivery.html#phase-3-fe-release-to-production-engineering-pe-handoff) | [Rhino Drafting](/standards/rhino-drafting/) | [Layer Organization](/standards/layer-organization/) | [Epicor Job Management](/tools/epicor/job-management.html) | [Glossary](/reference/glossary.html)

The checklist below is still yours. The form checks the model, copies the standard handoff, and posts the result. Field-by-field form instructions and the `@release-bot` commands are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).

## How do I set up the PE release folder?
{: #how-to-setup-release-folder}

Leave the release folder alone. The form creates it from `_PROJ.JOB_ScopeDescription` when the job does not have one, and it does not rename a folder that already exists. **Never rename the folder afterwards**, and never add a suffix such as `_Partial Releases`.

Save the PE model in the job's `01_FE_Models` folder. The form copies it, the approved submittal, and the shipping-components workbook into **`Fabrication_Handoff`**. You still copy ancillary documents into that folder by hand. `Production_Drawings` and `Production_Files` belong to PE.

## How do I set up a manufactured parts (MFG) folder?
{: #how-to-setup-mfg-folder}

A manufacturing job (WC or MT) gets its own release folder directly in `03_PE_Releases`. The form creates it from the same template when it is missing, named with the Epicor **job number** (for example `1130.M.005` or `1130.W.005`). Its Rhino file is named with the Epicor **part number**: `PROJ.MT.XXXXX_PE_YYYYMMDD.3dm` or `PROJ.WC.XXXXX_PE_YYYYMMDD.3dm`. Save that file where the form can find a PE-named model. The form copies it into `Fabrication_Handoff`. A manufacturing job does not get a shipping-components workbook from the form. There is no separate `00_MT_WC_IP_MfgParts` folder.

## How do I clean and prepare the PE Rhino file?
{: #how-to-clean-pe-file}
<a id="how-to-create-pe-file"></a>

Run **Purge** (remove unused blocks, layers, styles), **SelDup** (remove duplicates), **SelBadObjects** and **SelOpenPolysrf** (fix geometry issues), **SelExtrusion** + **ConvertExtrusion** (convert extrusions to polysurfaces). Remove all layouts unless required. Verify part name uniqueness with **SelName**. Name the file `[EpicorCode]_PE_YYYYMMDD.3dm` and save it in the job's `01_FE_Models` folder. A name ending in `_FE.3dm` is the working model. Keep working in that file.

## How do I upload shipping components to Epicor?
{: #how-to-upload-scs}

Navigate to **UD40** (or **UD37** for a CMG list). Copy ProjectID, JobNum, SC PartNum, Description, and Order Qty columns from the SC Excel file (excluding headers). Right-click in the workbench → **Paste New**. Click **Update** and refresh. Open the **Project** filter to confirm records processed.

The form reads UD40 and writes `<job>_SHIPPING_COMPONENTS.xlsx` into `Fabrication_Handoff`. A workbook already there is left alone. Shipping components that are in the model but not in UD40 are added to the list with `UNSET` for the description and the order quantity, so someone has to fill those in before the sheet is pasted into UD40. A CMG list stays in UD37, so the form writes no workbook for a CMG job. Do not place the export in the handoff yourself.

## How do I complete the Epicor release process?
{: #how-to-epicor-release}
<a id="how-to-complete-epicor-release"></a>

In **Job Entry**, for each BOM line verify: **Engineering Complete** checked, **Fixed Quantity** checked (unless catalog), **Make Direct** for MFG parts, all materials have a Part Master. Append any engineering comments to the part description. Check **BOM Complete**.

Answer **Release job in Epicor?** on the form. Yes sets Released only when the check found no errors, the job is already approved, it is a standard job, and the project name does not contain the word CMG. The write is on the company that owns the job, CWK Associates or Digifabshop. A job on any other company is left unchanged. The form never clears Released. You do not click **Release** for a job you asked the form to release. `@release-bot` can set or clear Released later, without those gates, and that change is a line on the job's log thread. See [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).

## How do I submit the FE to PE Release form?
{: #how-to-submit-release-form}

Open the [FE to PE Release form](https://airtable.com/app2X7JU998GzDUWj/pagcyNfJ6zPtbXXbv/form) in the Airtable base **Releases & Requests**. One submission is one job. The job stays on the form until Prod Eng is complete, so a released job can be filed again. Choose Complete, Partial, or Final partial. Answer **Release job in Epicor?** Paste a Box link to the PE `.3dm`. A name that contains `PE` is the model, including a description between `PE` and the date, and the link can sit anywhere. The handoff copy is renamed with the date. Leave the link blank, link a name without `PE`, or link a working `_FE` file, and the form takes the newest PE-named `.3dm` from the job's `01_FE_Models` folder. Paste a Box link to the submittal PDF, or leave it blank. A blank PDF link takes a For Record PDF in `01_Outgoing`, then the newest PDF in `02_Returned`. Notes are copied onto the channel post, including a handoff-meeting request or late-start coordination.

Submitting the same release again, the same partial number or another complete release, replaces that handoff file. The earlier file stays in the folder, with superseded and the time in its name. The channel reply is one line and mentions only the site tag. The shipping-components workbook already in the folder is left alone.

The release post mentions the project's PM and one site tag, `@NY` or `@CO`. You do not type that mention on the form's post. A CMG release is posted with `@CMG`. The PM and the site tag stay off that post, and the project's General channel is skipped. The full field list, the two Teams messages, and later partials are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).

## How do I handle a late release (after scheduled start date)?
{: #how-to-handle-late-release}

Coordinate with adjacent departments before submitting. State the coordination in the release form **Notes** field. The late release impacts the [Scheduling Chain](/onboarding/scheduling-chain.html) — downstream operations may need rescheduling.

## How do I request a handoff meeting with PE?
{: #how-to-request-handoff-meeting}
<a id="how-to-determine-handoff-meeting"></a>

A handoff meeting is mandatory when: custom tooling/dies are needed, oversized parts require special nesting, complex "By Others" integration exists, or details deviate from company norms. Request the meeting in the FE to PE Release form **Notes** field. PE may also request a meeting after file review.

This page has two parts: a **pre-release checklist** (what must be true before you submit the **FE to PE Release** form) and a **step-by-step procedure** (how the files are organized, what you still do in Epicor, and how the form files the handoff). Complete the checklist first, then follow the procedure.

---

## Pre-release checklist
{: #pre-release-checklist}

> **Run the [FE Release Diagnostic Tool](/tools/diagnostic.html) before certifying this checklist.** The tool automatically validates most of the items below and must be run on every PE release handoff file. Address all failures before proceeding. The diagnostic can also be launched directly from the Engineering Toolkit against your currently open file.

By submitting the **FE to PE Release** form, you certify that your deliverables meet the requirements below (aligned with department standards). Answering Yes to **Release job in Epicor?** asks the form to set Released when every gate is clear. A check that finds errors still files the handoff and leaves Epicor as it is. A check that cannot run files nothing.

### Approval prerequisites
{: #approval-prerequisites}

- **Build strategy**: The Project Advisor has reviewed how the work will be fabricated, shipped, and installed. The venue is the working session before modeling, then the ongoing work with the lead. The timing is before this release. **PA Approved** is checked in Epicor where the project uses it. The shop-drawing package has its own review: the PM's card, once for each issue, before the set goes to the client.
- **Client review**: The client has reviewed the submittal (drawings, models, mockups, samples) and approved; **Submittal Status** is set to **Approved** in Epicor (or **N/A** when client approval does not apply), and **Submitted Date** reflects the last submittal or resubmittal.

### 1. Rhino model geometry and hygiene
{: #checklist-rhino-geometry}

For command-level detail, see [Rhino Drafting](/standards/rhino-drafting/) and [Part Naming](/workflows/fabrication-engineer/part-naming.html).

- **Cleanup**: Run **Purge** to remove unused blocks, layers, and styles; run **SelDup** to remove duplicate geometry. No layouts (and no layout-only layers/blocks) in the release file unless required by standards. No empty layers. No nested "assembly" blocks that violate release conventions.
- **Object integrity**: No bad objects (**SelBadObjects**), no open polysurfaces (**SelOpenPolysrf**), no extrusions where polysurfaces are required (**SelExtrusion**); use **ConvertExtrusion** where needed.
- **Part name uniqueness**: Unlike geometries must not share the same part name. Use **SelName** and step through names so each name refers only to identical parts (or a single part). If two unlike parts shared a name, split names using the next unused **P###** in the series for the shipping component.
- **Naming conventions**: File name, polysurface, and block names match team standards and Epicor/database compatibility. Hardware blocks use bracketed hardware tags; manufactured linked blocks follow MFG part format. **UserText**: Standard document and object keys (thickness, volume, project ID, etc.) are populated via the [Engineering Toolkit](/workflows/fabrication-engineer/toolkit/).
- **Material thickness**: Modeled thickness matches physical materials within company tolerances; confirm stock-on-hand thicknesses with Production Management when needed. Commonly used materials should have thicknesses recorded in Epicor part attributes for reference. Non-finish-grade plywood ("shop ply") is typically undersized relative to nominal — model undersized per historical trends (e.g. 0.75" nominal shop ply modeled at 0.72"). Dimensionally stable materials (MDF, MDO) and custom sheet goods (pre-lam layups, etc.) are typically within tolerance and modeled at nominal. Any uncommon or specialty sheet good must be checked with a micrometer. See [Material Modeling](/standards/layer-organization/material-modeling.html) for the 3/4" plywood exception, [Actual Material Thicknesses](/reference/reference-tables/actual-material-thicknesses.html) for other known nominal-vs-actual discrepancies, and team practice for anything not yet on that list.
- **Bent metal**: Correct inside bend radius and thickness; 2D flat patterns/unfolds include appropriate bend deductions.

### 2. Layering and organization
{: #checklist-layers}

See [Layer Organization](/standards/layer-organization/) and [Codes & Tags](/standards/layer-organization/codes-and-tags.html).

- Layer names begin with the material tag pattern required for BOM alignment (e.g. **03_CWKA-FE::PUR::…** / **MFG** parent structure as documented). Handoff layers live under the correct FE PUR/MFG parents; **CON** reference data on **03_CWKA-FE::CON** as applicable.
- Purge construction-only geometry from the release file. "By Others" geometry may remain when it drives machining coordination.

### 3. ERP, BOM, and material validation
{: #checklist-bom-erp}

See [Epicor Job Management](/tools/epicor/job-management.html), [Takeoffs](/workflows/fabrication-engineer/takeoffs.html), and [Part Management](/tools/epicor/part-management.html).

- **BOM sync**: Every material tag used in the Rhino model appears on the Epicor BOM; cross-check tags in the model against the BOM.
- **Parts master**: Every BOM line ties to a row in Epicor **Parts** (no improvised "part-on-the-fly" lines). Request global materials via the [Part Requests workflow](/tools/releases-and-requests/part-requests/engineer-guide.html). A new GM part is on the NY site when the thread says it is active in both companies. Project-specific and manufactured parts are created in Part Entry.
- **Related operation**: Each material is assigned to the correct **Rel Opr.** (Related Operation). Post-release BOM changes must be flagged with **Added Mtl** per Epicor practice.
- **Takeoffs**: BOM gross quantities and board footage follow company standards; solid lumber (SL) minimum dimensions belong in the material description where required.
- **Fixed quantity**: **Fixed QTY** is verified for each material **except** where CMG rules differ—so parent job quantity does not incorrectly multiply materials.
- BOM quantities reflect minimum material required for the build strategy — no bulk overage added. Overage is a PM/Purchasing decision applied at the project INV job level. See [Overage, Extras & Process Waste](/workflows/fabrication-engineer/overage-and-extras.html).

### 4. Production readiness and tooling
{: #checklist-production-tooling}

See [Shipping Components](/workflows/fabrication-engineer/shipping-components.html).

- **Shipping components**: Model is split into shipping units. A shipping component is a completed rigid assembly that leaves the shop with one tag. Multiples of **like** geometry may share one SC; **unlike** loose parts cannot share a single SC number.
- **Assembled, not exploded**: The release model must be modeled **assembled and grouped by shipping component** — not exploded for visualization. An exploded model doesn't match a physical SC and breaks the SC-to-geometry correspondence PE relies on.
- **ERP upload**: Upload the shipping components list to **UD40** (Shipping Components — Kinetic workbench), or **UD37** for **CMG** jobs. Names and quantities must match the model.
- **Tooling**: Verify shop bed sizes (e.g. NY CNC 5×12, metal laser 5×10), site drill conventions, and for laser: hole diameter not smaller than material thickness. Support PM/Purchasing to order new dies or custom tooling before job start when needed.
- **Nesting**: Parts fit within sheet rules—not the full nominal sheet is nestable. Use **1/2"** perimeter clear for wood CNC; **greater of 1/4" or material thickness** for metal laser unless otherwise specified.
- **Manufactured part jobs**: Coordinate with the Project Advisor (PA); submit the Job Request Form, create folders, and remember MFG jobs can release ahead of parent jobs.

### 5. Final handoff and documentation
{: #checklist-final-handoff}

- **PE Rhino file names** (prefix before `_PE`):  
  - **Standard job**: `PROJ.NUM` — e.g. `1105.007_PE.3dm`, `1105.007_PE_20250124.3dm`  
  - **Manufactured part**: `PROJ.MT` or `PROJ.WC` + five-digit part — e.g. `1103.MT.00004_PE.3dm`  
  - **Catalog item**: two-character account + two-character category + three digits — e.g. `CM.BE.001_PE.3dm`  
  - **Catalog manufactured part**: account + MT or WC + five digits — e.g. `CM.MT.00005_PE.3dm`  
  - **Isodate** after `_PE` when using date form: `PROJ.JOB_PE_20250124.3dm`
- **File organization**: The form copies the standard set into `03_PE_Releases/PROJ.JOB_ScopeDescription/Fabrication_Handoff`: the purged PE Rhino file, the shipping-components workbook from UD40, and the **approved submittal drawing**. A pasted PDF link is that drawing. A blank link takes a PDF in `01_Outgoing` whose name ends in `for record.pdf`, or the newest PDF in `02_Returned` when there is no For Record. Submitting the same release again replaces that handoff file and keeps the earlier file, with superseded and the time in its name. The shipping-components workbook already there is left alone. Do not put files in PE's own `Production_Files` or `Production_Drawings`. Add ancillary documents by hand — see below.
- **Ancillary documents**: Any document outside the standard submittal set that PE requires to process the job, and any additional pages FE creates, must be added by hand to `Fabrication_Handoff` alongside the approved submittal drawing. Examples include veneer takeoff drawings, hardware cut sheets for non-standard components, or specialty fabrication references. These documents may also exist in their canonical location elsewhere in the project folder (e.g. `04 Purchasing/02_Approved Part Drawings`) — copy them; do not rely on PE to locate them independently.
- **Geometry state**: Model reflects geometry as it comes **off the machine** (e.g. sharp corners where round-overs are bench-applied).
- **PDFs**: Prefer **vector** PDFs where possible; each shipping component called out clearly on drawings.
- **Epicor (job level)**: **Engineering Complete** checked per material after quantity/part verification; **BOM Complete** and **Field Dimensions Received** complete; **Fabrication Engineer** (may appear as **Production Team** on Job Entry) set to your name.

### Communication and handoff meeting
{: #communication-handoff-meeting}

- Submit the **FE to PE Release** form. The release post @mentions the project's PM and one site tag, `@NY` or `@CO`. On a later partial, type those mentions yourself in the reply. A CMG release is posted with `@CMG`. The PM and the site tag stay off that post.
- If release is **after** the scheduled start date, coordinate with adjacent departments and state that coordination in the release post **Notes**.
- **Mandatory handoff meeting** when any apply: custom tooling/dies; oversized parts needing special nesting; complex non-standard "By Others" integration; details that deviate from established company norms. Request the meeting in the form **Notes**; PE may also request a meeting after file review.

---

## Step-by-step procedure
{: #step-by-step-procedure}

### 1. Understand the job structure
{: #sop-job-structure}

For detailed definitions, see the [Glossary](/reference/glossary.html).

- **Group Submittal**: A package of multiple jobs submitted together to the client.
- **Primary Job**: Subset of the project or group submittal.
- **WC Jobs**: Wood Component manufacturing jobs.
- **MT Jobs**: Metal Component or Kit of Parts manufacturing jobs.

**External Engineering (EXT) jobs.** Vendors do not return Rhino files. The whole path from package to release is on [External Engineering](/workflows/external-engineering/), and the steps below are on [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html). After the client approves the vendor's deliverables, post-processing begins. It is the usual post-submittal work plus a few vendor-specific steps: translating the vendor's files into a conformant Rhino file and creating the job's `01_FE_Models` assets. The Managing Fabrication Engineer assigns the job's Post-Submittal task on the engineering schedule by capacity, so the engineer doing it varies from job to job. From there the release is the same as any other: the release finder and the QC check read the model in `01_FE_Models`, never the vendor's returned files. On these jobs **PA Approved** is set in Epicor when the Package Prep owner sends the package to the PM, because the package preparer stands in for the PA. See [How do I send the package to the PM?](/workflows/external-engineering/package-prep.html#how-to-send-to-pm).

### 2. File organization and folder setup
{: #sop-file-organization}

#### Where the folder lives

```
Awarded / <project> / 03 Engineering / 02_WORKING_Drawings_Models / 03_PE_Releases
```

The project folder is the one under Awarded whose name starts with the project number.

#### The release folder

The form creates the job folder from `_PROJ.JOB_ScopeDescription` when the job does not have one, for example `1102.011_Maitre D Stand`. It leaves an existing folder's name as it is. Do not rename it, and do not add `_Partial Releases`.

A manufacturing job gets its own release folder in `03_PE_Releases`. There is no `00_MT_WC_IP_MfgParts` folder.

The form copies this into **`Fabrication_Handoff`**:

- The PE model, renamed with the date and, for a partial, the partial number. A linked `.3dm` whose name contains `PE` is that model, wherever the link sits. A blank link, a name without `PE`, or a working `_FE` file uses the newest PE-named model in `01_FE_Models`
- The approved submittal. A pasted PDF link is the file. A blank link takes a For Record PDF in `01_Outgoing`, then the newest PDF in `02_Returned`
- The shipping-components workbook from UD40, for a standard job. A workbook already in the folder is left alone

Submitting the same release again replaces that handoff file. The earlier file stays beside it, with superseded and the time in its name.

You add, by hand, any additional pages and any ancillary documents PE needs (veneer takeoff drawings, hardware cut sheets, specialty fabrication references), even when those files also live elsewhere in the project folder.

`Production_Drawings` and `Production_Files` belong to PE: leave them alone.

#### Partial releases

A job whose parts are not all ready together is released in parts. Every partial goes into the job's **existing** PE release folder. Do not create a second folder and do not rename the first.

The first release is the form. That opens the thread in **FE to PE Releases** and copies the first set. Each later partial is files you add to the same `Fabrication_Handoff`, then a reply under that post: `@release-bot RELEASE PARTIAL n`. Put `_PARTIAL-NN` in the file name, counting up from `01`: `1105.009_PE_20260105_PARTIAL-02.3dm`. A release that is not partial has no suffix. The bot records the partial and can set Released. It does not copy files and does not replace a file already there. Include the last partial. A CMG partial mentioned through the bot uses `@CMG`. `RELEASE FULL` on a thread that only has a form filing is stored as a complete release. The job stays on the form until Prod Eng is complete. Submit the form again, with the same release number, to replace that handoff file. The commands are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).

#### File naming conventions

> **Folders carry the scope description. File names never do.** A job folder is `[PROJ.JOB]_ScopeDescription` (for example `1105.007_Maitre D Stand`). Every file inside it is named from the job number alone, plus the type or date suffix shown below, and **never the scope description**. That includes submittal PDFs: the submittal front matter flow names them `[EpicorCode]_R<n>_YYYYMMDD.pdf` (revision number and date), and the file travels with that name. We are already running into file path character limits, and a scope description repeated in both the folder name and the file name is what pushes paths over.

- Rhino model: `[EpicorCode]_PE_YYYYMMDD`, or `[EpicorCode]_PE_YYYYMMDD_PARTIAL-NN` for a partial release (see also **PE Rhino file names** in the checklist above for catalog/MFG patterns).
- Approved submittal drawing PDF: keeps the name the submittal front matter flow gave it, `[EpicorCode]_R<n>_YYYYMMDD`. For Record versions have `FOR RECORD` appended to the end of the name and live in the submittal folder's `01_Outgoing`.
- SC list: `[EpicorCode]_SHIPPING_COMPONENTS`

### 3. Model and drawing preparation
{: #sop-model-drawing}

Refer to [Rhino Drafting](/standards/rhino-drafting/) for drafting standards and the [pre-release checklist](#pre-release-checklist) for release-specific requirements.

### 4. Epicor release process
{: #sop-epicor-release}

For more information on Epicor, see [Epicor Usage in Engineering](/tools/epicor/) and [Job Management](/tools/epicor/job-management.html).

1. Navigate to **UD40**: Shipping Components — Kinetic workbench (use **UD37** for CMG — see [Glossary](/reference/glossary.html)).
2. In the shipping components Excel sheet for the job, copy the ProjectID, JobNum, SC PartNum, Description, and Order Qty columns, excluding the headings.
3. On the workbench page, right-click and **Paste New**.
4. Repeat for all jobs being released (you can paste multiple jobs before refreshing).
5. Click **Update** in the top-right dropdown and refresh the page.
6. Open the **Project** filter to confirm records processed successfully.
7. Go to Epicor **Job Entry**.
8. For each BOM line:
   - **Engineering Complete**: Quantities verified.
   - **Fixed Quantity**: Checked unless releasing catalog items — confirm with PM or Managing Fabrication Engineer.
   - **Make Direct**: For manufactured parts only.
   - All materials have a Part Master.
9. **NOTE**: Job-specific engineering comments on BOM materials (e.g. pull from inventory, PM to verify, use alternate if unavailable) must be appended to the **part description** on the BOM.
10. **BOM Complete**: All parts and materials accounted for.
11. Leave **Release** for the form. Answer Yes on the form when you want Released set, and only when the gates on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html) are clear. The write is on the company that owns the job, CWK Associates or Digifabshop. A manufacturing job, a project whose name contains the word CMG, and a job on any other company are left unchanged by the form.

### 5. Form submission (FE to PE release form)
{: #sop-fe-pe-form}

Open the [FE to PE Release form](https://airtable.com/app2X7JU998GzDUWj/pagcyNfJ6zPtbXXbv/form) in the Airtable base **Releases & Requests**. Complete [Phase 3](/onboarding/project-delivery.html#phase-3-fe-release-to-production-engineering-pe-handoff) and the [pre-release checklist](#pre-release-checklist) before submitting.

One submission is one job. To release several jobs, submit once for each.

- **Release type**: Complete, Partial, or Final partial
- **Release job in Epicor?**: Yes or No
- **Box link**: the PE `.3dm`. A name that contains `PE` is filed, including a description between `PE` and the date, wherever the link sits. Blank, a name without `PE`, or a working `_FE` file takes the newest PE-named model from `01_FE_Models`
- **Submittal PDF**: a Box link to the drawing, or blank. Blank takes a For Record PDF in `01_Outgoing`, then the newest PDF in `02_Returned`
- **Notes**: included manufacturing jobs, a handoff meeting request, or late-start coordination

The form posts in **FE to PE Releases** and mentions the project's PM and `@NY` or `@CO`. A CMG release is posted with `@CMG`. The PM and the site tag stay off that post. Field details, what the post means, and `@release-bot` are on [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html).

A job that is part of a grouped submittal has no submittal folder of its own for the group's approved PDF (`1162.GS.001_<title>`). The form does not look in the group's folder, so paste a link to that PDF in the **Submittal PDF** field. A manufacturing job's approved submittal is taken from each parent job's submittal folder. Highlight that job's scope in the production drawing set yourself. The form does not build that callout. Submit the manufacturing job on its own form once its PE model is in place.
