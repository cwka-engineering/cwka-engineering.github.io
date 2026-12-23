---
layout: default
title: FE Release Diagnostic Tool
permalink: /tools/diagnostic.html
parent: Tools
nav_order: 6
corpus_tags: [fe-release]
---

# FE Release Diagnostic Tool

An automated validator that checks a PE release handoff `.3dm` file against the published [FE to PE Release Checklist](/workflows/fe-to-pe-release.html). Running it before every release is required.

> **Related**: [FE to PE Release](/workflows/fe-to-pe-release.html) | [Engineering Toolkit](/workflows/fabrication-engineer/toolkit/) | [BOM Procedures](/workflows/fabrication-engineer/bom-procedures.html)

## What It Does

The tool opens a `.3dm` file, runs a set of validators across three categories, and reports which rules passed, which failed, and specifically which objects or layers are responsible. It covers **most of the items on the FE to PE Release Checklist** — the remaining items require human judgment and cannot be automated.

It does **not** require Rhino to be installed.

## Where to Find It

The executable lives at:

```
Box / DFW CWKA Internal / _ENG-RESOURCE / FE Release Checklist + Diagnostic /
```

Use the most recent dated build (e.g., `FE to PE Release - Diagnostic - 20261210.exe`).

## How to Use (Standalone GUI)

1. **Launch** — double-click the executable
2. **Load a file** — drag and drop a `.3dm` onto the drop zone, or click the drop zone to browse
3. **Review results** — validation runs automatically; results are grouped by category with a status for each rule
4. **Expand rules** — click any rule to see which specific objects or layers failed and why
5. **Optionally toggle rules** — use the checkboxes to disable rules that don't apply to the current job, then re-run
6. **Address issues** — fix problems in Rhino, reload the file, re-run until clean

## Validator Categories

| Category | Scope |
|---|---|
| **Document Structure** | File-level checks — layers, named views, template conformance |
| **Model Objects** | Geometry checks — part naming, object properties, layer assignment |
| **ERP Integration** | Epicor-facing checks — part numbers, BOM consistency, job linkage |

Each rule returns one of four statuses:

| Status | Meaning |
|---|---|
| ✅ Passed | No issues found |
| ℹ️ Passed with info | Passed but something worth reviewing |
| ⚠️ Warning | Potential issue — review before release |
| ❌ Failed | Rule not met — must be resolved before release |

### Rules worth knowing
{: #rules-worth-knowing}

- A dot-release number is valid in file and part names, for example `1148.032.1_PE.3dm`. A description before `_PE`, or a three-digit suffix, is a warning.
- Missing part user text is a warning.
- Construction inside a hardware block is not scored, including a `GM.HW` block missing its angle brackets. A loose brep on the hardware layer that belongs to no block is a warning.
- When a part's dimension is blank or negative, the check measures it from the render mesh.

## How to work through the findings
{: #how-to-work-through-findings}

1. **Open the [Action Plan](#action-plan) first.** It lists the root problems in order. Fix from the top: one fix often clears many findings.
2. **Then expand the failed rules** to see the specific objects and layers. In the exported workbook, the **GUID** column finds an object in Rhino with `_SelId`.
3. **Fix in Rhino, save, reload and re-run.**

### What "must be resolved" means
{: #what-resolved-means}

Every **Failed** rule is resolved in one of two ways:

- **Fix it**, then re-run until it passes.
- **If the rule does not apply to this job**, clear its checkbox, re-run, and say which rule and why in the release **Notes**. The standalone tool, the Toolkit assistant and the form check all run the same checker, but the checkbox applies only to your open session. The form runs with the default rules, so a rule you cleared still runs there, and your note explains the finding.

Turning a rule off because it is inconvenient to fix does not resolve it. If you are not sure whether a rule applies, ask your Managing FE.

**Warnings** are for review: check each one, and fix it if it is real.

## Draft and release checks

The same checks run at two stages. The standalone tool checks at the **draft** stage, which suits a file you are still working on. The check the [FE to PE Release form](/tools/releases-and-requests/fe-to-pe-releases.html) runs is the **release gate**. A few job milestones that other people set are softer while you draft:

| Check | Release gate | Draft |
|---|---|---|
| BOM Complete not set | Error | Warning |
| Field Dimensions Received not set | Error | Note |
| PA Approval or Client Approval not set | Note | Note |
| A material not marked Engineering Complete | Error | Warning |
| Job already Released while other errors exist | Error | Warning |

A clean standalone run can therefore still show errors at the form. The form also tells the checker the release type, so a partial or final partial release is not faulted for the job already being Released.

## Action Plan

After validation completes, click **Action Plan**. It shows the checker's own list of what to fix first, built from the root findings so that problems caused by another problem are not repeated. Each numbered step says what to do, and some note what else the fix clears. Smaller items can appear on one line below the steps. No AI is involved.

Use it when you have multiple failures and are not sure where to start.

## Export to Excel

Click **Export** to save the full issue list as an Excel file. The default name is `<your file>_QC_Findings.xlsx`. The first sheet, **Action Plan**, gives the job and what to do next. It holds the same list as the **Action Plan** button. The detail sheets that follow are Document Structure, Model Objects, and ERP Integration, matching the validator categories. The FE to PE Release form's check saves the same workbook next to the model. Each row is one object or layer; columns correspond to individual validators. Status cells display emoji indicators (✅ ℹ️ ⚠️ ❌ or N/A) that are sortable and filterable for quick triage.

The **GUID** column (Model Objects sheet only) lets you locate a specific object in Rhino using the `_SelId` command.

## Running from the Engineering Toolkit (In-Rhino)

The Engineering Toolkit includes a button that runs the diagnostic on the **currently open Rhino file** and immediately launches the wiki assistant pre-loaded with the results.

**How to use:**
1. Open your PE release file in Rhino
2. In the Engineering Toolkit, click the **Assistant** button (next to Reset)
3. The tool runs headlessly in the background
4. The wiki assistant opens with full context of your file and findings
5. Ask it questions directly — e.g., *"which shipping components are flagged?"* or *"what should I fix first?"*

The assistant can answer using both wiki knowledge and the specific details of your file.

## First-Time ERP Login

The first time you run the tool (standalone or via toolkit), it will prompt for your Epicor username and password if you have not previously logged in through the Engineering Toolkit. Credentials are saved securely on your machine and not re-prompted on subsequent runs.

## Requirement

All FEs are required to run their PE release handoff model through the diagnostic tool and resolve any failures before submitting the [FE to PE Release](/workflows/fe-to-pe-release.html) form. That is the engineer's own bar. The form then runs a separate check. A failed form check still files the handoff. A check that cannot run files nothing. The checklist item for the diagnostic is under [Pre-Release Checklist](/workflows/fe-to-pe-release.html#pre-release-checklist).
