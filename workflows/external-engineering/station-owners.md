---
layout: default
title: Station Owners and Who Does What
permalink: /workflows/external-engineering/station-owners.html
parent: External Engineering
grand_parent: Workflows
nav_order: 1
corpus_tags: [general]
---

# Station Owners and Who Does What

> **Related**: [External Engineering](/workflows/external-engineering/) | [Package Prep](/workflows/external-engineering/package-prep.html) | [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) | [Adjacent Roles & Interfaces](/reference/adjacent-roles/)

*Current as of 2026-12-22.*

Each of the four stations has an owner. The procedure pages name owners, not people. The tracker shows [who is who](#who-is-who).

There is generally no Lead Engineer on an External Engineering job. That work falls to the Package Prep owner or the Client Submittal owner, depending on capacity. Once a job has left Package Prep, the Client Submittal owner takes over the Package Prep owner's follow-up work on it: issues for the PM, material questions, and spec changes.

## Roles

| Role | What they touch | When |
|---|---|---|
| **Package Prep owner** | The job's Package Prep row in the tracker. Scopes the job and links the Vendor on the job. Raises questions for the PM. Completes the material specs and puts the material schedule in the package. Builds the package in the job's package folder. Sends the package to the PM, which sets **PA Approved** in Epicor. Hands the approved package to the Initial Vendor Draw owner | From the moment the job appears in the tracker until the PM approves the package |
| **Initial Vendor Draw owner** | The job's Initial Vendor Draw row. Sends the package to the Vendor. Answers the Vendor's questions in the Vendor's Teams thread. Reviews each Vendor return. Sends the drawings to the PM for approval | From the PM's approval of the package until the PM approves the Vendor's drawings |
| **Client Submittal owner** | The job's Client Submittal row. Records how the client returned the drawings. Marks up the client's comments for the Vendor and sends them. Reviews the Vendor's revisions and sends each resubmittal to the PM. After the client approves the drawings, releases the job to Post Processing | From the first client submittal until the file is released to Post Processing |
| **Post Processing owner** | The job's Post Processing row, the engineering schedule, and the job's `01_FE_Models` folder. Does the post-submittal work, translates the Vendor's returned files into a conformant Rhino model, and releases the job to PE | From release to Post Processing until the job is released to PE. Before the job is *Ready for Post-Submittal*, the External Engineering team reviews the Vendor's 3D model, collects the field dimensions, sends them to the Vendor, and reviews the adjusted model |
| **Project Manager (PM)** | Approvals cards in Teams, the job's thread in the project Team's **EXT Engineering** channel, Epicor, and the job's `02_Returned` folder. Approves or rejects the package. Answers questions that can hold the job. Approves or rejects the Vendor's drawings and each resubmittal. Sends the set to the client, records the client's answer in Epicor, and files the client's markups. Owns RFIs and scope changes | When the team asks: the package, a question, the drawings. Then at each client round |
| **Core FE and PE** | The normal [FE to PE Release](/workflows/fe-to-pe-release.html). The Post Processing owner is a core FE engineer and submits the release. PE receives it like any other release | After Post Processing |
| **Managing FE** | The engineering schedule and the Post Processing row's **Assignee**. Assigns each job's post-submittal work to a core FE engineer, by capacity, in Epicor. The row's Assignee fills from the schedule's Dash Engineer, which follows Epicor at each calibration, so the Post Processing owner varies from job to job | When the job nears Post Processing |
| **Master Scheduler** | Epicor jobs and their schedule, as on any project (see [Adjacent Roles & Interfaces](/reference/adjacent-roles/#master-scheduler)). The tracker's PE start and client submittal target dates are read from Epicor, so a date changed there changes in the tracker | Not a step in this process. Their Epicor dates set the tracker's deadlines |
| **Vendor** | The dated Sent folder in Box they are invited to, the Vendor's own Teams thread for the job, and the Box File Request they upload to. Draws the job and returns Autodesk Inventor files and flattened PDFs. Vendors do not work in Rhino and have no Epicor or toolkit access | From each send until each return, at Initial Vendor Draw and again for each client revision |

## Who acts at each station

| | Package Prep | Initial Vendor Draw | Client Submittal | Post Processing |
|---|---|---|---|---|
| **Package Prep owner** | Owns: scopes, asks, builds, sends to PM | Hands the package over | | |
| **Initial Vendor Draw owner** | | Owns: sends to the Vendor, reviews, sends to PM | | |
| **Client Submittal owner** | | Takes over follow-up work (issues, material questions) | Owns: client rounds, Vendor revisions, resubmittals, release to Post Processing | |
| **Post Processing owner** | | | | Owns: Rhino model, release to PE |
| **PM** | Answers questions; approves the package | Approves the drawings | Sends to the client; records the answer in Epicor; approves resubmittals | Answers questions if raised |
| **Vendor** | | Draws and uploads | Revises and uploads | Returns the 3D model and adjusts it to the field dimensions |
| **Managing FE** | | | | Assigns the owner |
| **Core FE and PE** | | | | FE to PE release |

Questions for the PM can be raised from any station. They post in the job's thread in the project Team's **EXT Engineering** channel. A Vendor's question goes to the station owner in the Vendor's own thread, not to the PM.

## Who is who
{: #who-is-who}

The External Engineering Tracker shows who holds each station for every job. **Job Summary** lists the Package Prep, Initial Vendor Draw, Client Submittal and Post Processing assignees side by side. An empty one means nobody is assigned yet. The Managing FE assigns Post Processing.
