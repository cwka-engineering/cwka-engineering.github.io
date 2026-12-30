---
layout: default
title: External Engineering
permalink: /workflows/external-engineering/
parent: Workflows
nav_order: 4
has_children: true
corpus_tags: [general, pm]
mermaid: true
---

# External Engineering

> **Related**: [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html) | [FE to PE Release](/workflows/fe-to-pe-release.html) | [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html) | [Adjacent Roles & Interfaces](/reference/adjacent-roles/) | [Glossary](/reference/glossary.html)

*Current as of 2026-12-22.*

Some jobs are drawn by outside firms instead of by core FE. These firms are **Vendors**. The **External Engineering team** prepares each job's package, sends it to the Vendor, reviews what comes back, and carries the drawings through the client submittal. Then a core FE engineer turns the Vendor's files into a Rhino model and releases the job to PE the normal way.

The team tracks every job in the **External Engineering Tracker**, an Airtable base with one row per job and one row per station. This page is the overview. The step-by-step pages are listed at the bottom.

## When a job is External Engineering

A job is External Engineering when its parent job is marked **external drafting** in Epicor. The mark is set by hand on the production job's header in Epicor. Which Vendor firm draws the job is the External Engineering team's choice, made in the tracker by linking a Vendor on Job Summary; Epicor does not hold it. The Vendors table in the External Engineering Tracker has the current list.

Once a parent job is marked and is not closed, it appears in the tracker within the hour, on weekdays. Manufacturing jobs (`####.M.` and `####.W.`) are not added. An engineering dot release is. The job's dates (PE start and the client submittal target) come from Epicor and follow it when they change there.

## The four stations

A job moves through four stations, in order. Each station has an owner, and the job is handed off when that station's last step is done.

```mermaid
flowchart LR
  A["Package Prep<br/>Scope, questions to the PM,<br/>material schedule, package"]
  B["Initial Vendor Draw<br/>Vendor draws it,<br/>team and PM review"]
  C["Client Submittal<br/>Client rounds and<br/>Vendor revisions"]
  D["Post Processing<br/>Core FE builds the<br/>Rhino model"]
  E["FE to PE release<br/>(the normal release)"]
  A -->|"PM approves the package"| B
  B -->|"PM approves the drawings:<br/>sent to client"| C
  C -->|"File complete, released<br/>to Post Processing"| D
  D --> E
```

| # | Station | Who acts | Hands off when |
|---|---|---|---|
| 1 | **Package Prep** | The Package Prep owner; the PM answers questions and approves the package | The PM approves the package |
| 2 | **Initial Vendor Draw** | The Initial Vendor Draw owner and the Vendor; the PM approves the drawings | The PM approves the Vendor's drawings. That approval is the moment the submittal goes to the client |
| 3 | **Client Submittal** | The Client Submittal owner and the Vendor; the PM sends each round to the client and approves each resubmittal | The Client Submittal owner releases the file to Post Processing |
| 4 | **Post Processing** | The Post Processing owner, a core FE engineer assigned per job by the Managing FE | The job is released to PE |

There is generally no Lead Engineer on these jobs. That work falls to the Package Prep or Client Submittal owner, by capacity. Who holds each role, and what each person touches, is on [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html).

## What the PM sees

The PM sees nothing of the Vendor's work until the team asks. The asks come in this order:

1. **The package.** An Approvals card in Teams with a link to the package folder. Sending it also sets **PA Approved** on the job in Epicor.
2. **Questions.** A question that can hold the job posts in the job's thread in the project Team's **EXT Engineering** channel. Answer in that thread. The team types the answer into the tracker.
3. **The drawings.** The same Submittal Approval card as an internal submittal (see [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html)). Approving it is what sends the job toward the client.

The PM still sends the set to the client, records the client's answer in Epicor, files markups in `02_Returned`, and owns RFIs and anything that looks like a scope change.

## Where the work reaches core FE

Vendors do not work in Rhino. They return Autodesk Inventor files and flattened PDFs. When the client approves the drawings, the job is released to **Post Processing**. It waits there for the Vendor's 3D model and the field-dimension adjustment, and then:

1. The Managing FE assigns the job's post-submittal work on the engineering schedule, by capacity, so the engineer varies from job to job.
2. That engineer does the usual post-submittal work, plus the Vendor-specific step: translating the Vendor's returned files into a conformant Rhino model in the job's `01_FE_Models` folder.
3. The job then goes through the normal [FE to PE Release](/workflows/fe-to-pe-release.html). The release form and its check read the model in `01_FE_Models`, never the Vendor's returned files. PA Approved is already set from the package send. Client Approval, BOM Complete and Field Dimensions Received are set as on any job.

For PE, an External Engineering job arrives like any other release.

## Pages in this section

| Page | What it covers |
|---|---|
| [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html) | Each role, what it touches and when, and who holds each station today |
| [Package Prep](/workflows/external-engineering/package-prep.html) | Scoping a job, questions to the PM, the material schedule, building and sending the package |
| [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | Sending the package to the Vendor, the Vendor's upload, the team's review, the PM's review |
| [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | The client's return, choosing how it came back, Vendor revisions, resubmittals, release to Post Processing |
| [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) | Turning the Vendor's files into a Rhino model and releasing the job to PE |
| [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | The job's package, Sent and Return folders, round names, and how uploads are named |
| [Notifications and Where to Look](/workflows/external-engineering/notifications.html) | Where each message lands and who gets it |
| [Material Specs for Vendors](/workflows/external-engineering/material-specs.html) | Why material specs must be complete at package handoff, and who completes them |
| [Troubleshooting](/workflows/external-engineering/troubleshooting.html) | A job that does not appear, an upload that is not filed, a send that is refused |
