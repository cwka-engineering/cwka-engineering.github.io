---
layout: default
title: Notifications and Where to Look
permalink: /workflows/external-engineering/notifications.html
parent: External Engineering
grand_parent: Workflows
nav_order: 7
corpus_tags: [general]
---

# Notifications and Where to Look

> **Related**: [External Engineering](/workflows/external-engineering/) | [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html) | [Package Prep](/workflows/external-engineering/package-prep.html) | [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Submittal Approval](/tools/approvals-process.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-12-22.*

An External Engineering job produces messages in six places. Each place has its own readers. The team's working updates stay on the tracker and in the Vendor's thread. The PM sees only what the team asks of them and the outward events of the job.

| Where it lands | Who reads it |
|---|---|
| **Teams Approvals card** | The person the card is addressed to: the Project Advisor and the project's PM for drawings, the project's PMs for a package, or the station owner for a Vendor return |
| **The job's thread** in the project Team's **EXT Engineering** channel | The project Team, including the PMs. Outward events only: the package and drawings with the PM, the PM's answer, the client's return, the handoff, and pointers to issues |
| **The issue's own post** in the project Team's **EXT Engineering** channel | The project Team. The people on the issue are mentioned |
| **The Vendor's own Teams thread** for the job | The Vendor and the External Engineering team. PMs do not see it |
| **Record comments** on a station row or the Job Summary row in the External Engineering Tracker | The External Engineering team, on the row |
| **The Monday PM email** | Each PM, with the Package Prep owner on cc |

A silent copy of some events is also kept in the job's thread in Engineering Bot - Firehose, for the record. See [The Firehose copy](#firehose).

---

## Every message, by event
{: #by-event}

"Mentioned" means a Teams or Airtable @mention, which notifies the person. Everything else is seen only by someone who looks.

### When the job arrives

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| The job appears in the tracker | The job's thread opens in EXT Engineering, headed with the job and its scope | The project Team | No one | No |
| Epicor moves the PE start or the client submittal target | Record comment on the Job Summary row | The team | No one | No |
| The job is closed, is a manufacturing job, or leaves the EXT list in Epicor | Record comment on the Job Summary row | The team | No one | No |
| Epicor closes the job at one site and opens it at the other | Record comment on the Job Summary row. A separate **Company changed** notice, posted for every job, goes to the Firehose thread and, for a parent job, the project's **General** thread | The team; the project Team (General) | No one | Yes |

### Package Prep

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| **Send to PM** sends the package | Approvals card titled **Package approval** and the job number. Record comment on the Package Prep row, including whether **PA Approved** was set in Epicor. "Package sent" post in the job's thread. Record comment on the Job Summary row | The PMs (card, thread); the team (comments) | No one. The card goes straight to the PMs | Yes |
| **Send to PM** is blocked | Record comment on the Package Prep row listing what is missing | The team | The person in **Package Assigned To** | No |
| The PM answers the package card | **PM Review Result** and a record comment on the Package Prep row. "Package approved" or "revisions requested" post in the job's thread, with the PM's comments. Record comment on the Job Summary row | The team; the PMs (thread) | No one | Yes |

### Issues (any station)

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| **Question Status** set to *question asked* | The issue's own post in EXT Engineering: the issue number, the question, who asked, who it is assigned to, the job, the type, and whether it holds the job. A pointer in each linked job's thread (no names, no question text). Record comment on each job's Job Summary row | The project Team | **Question Asked By** and **Issue Assigned To**, on the issue's post | No |
| **Question Status** set to *resolved* | A reply on the issue's post: who closed it, the date, and the **Answer**. A "resolved" pointer in each job's thread. Record comment on each Job Summary row | The project Team | No one | No |

### Initial Vendor Draw and Vendor revisions

These events work the same on the Initial Vendor Draw row and on the Client Submittal row.

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| **Send to Vendor** sends a round | A post in the Vendor's Teams thread with the folder link, the due date when the station has one, and how to upload. A Box invitation to the Vendor's Box contacts for that one folder. Record comment on the station row saying what was sent and where, with any open issues | The Vendor (thread, Box); the team (comment) | No one | Yes |
| **Send to Vendor** is blocked | Record comment on the station row: "Blocked — nothing was sent to the vendor", with the reason | The team | The row's **Assignee** | No |
| A round opens (a rejected return, *approved as noted*, or a *revise and resubmit* return) | Record comment on the station row with the folder link, naming the row's Assignee. The Vendor is not told until **Send to Vendor** shares the round | The team | No one | No |
| The Vendor's upload is filed | Record comment on the station row (one PDF, several PDFs, files but no PDF, or a file type it does not recognize). One receipt in the Vendor's thread. One review card in Teams Approvals for the batch | The team (comment, card); the Vendor (receipt) | No one. The card goes straight to the station owner | Yes, for a single-PDF upload only |
| The station owner answers the review card | Record comment on the station row: ready for the PM, or the next round's folder link | The team | No one | No |
| The Vendor asks a question | The Vendor's Teams thread. Nothing is posted by the tracker; tick **Open Vendor Inquiry** | The team | As the Vendor writes it | No |

### Sending drawings to the PM

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| **Send to PM** sends the drawings (first submittal or resubmittal) | Submittal Approval card, the Project Advisor first and the project's PM last; the tracker's PMs are mentioned as Reviewers. Record comment on the station row. "Submittal sent" or "resubmittal sent" post in the job's thread. Record comment on the Job Summary row. A Teams chat to the requester when the request goes out and when the front matter is built | The approvers (card); the PMs (thread); the team (comments, chat) | No one. The card goes straight to each approver | Yes |
| **Send to PM** after the client has approved (record copy) | No approval card. A notice in the job's thread and a record comment on the row | The PMs (thread); the team (comment) | No one | No |
| The card waits | Reminders on working days to whoever holds the card. After three working days the requester is told it is still open, then weekly | The approver; the requester | No one | No |
| **Send to PM** is blocked | Record comment on the station row: "Blocked — nothing was sent to the PM", with the reasons | The team | The row's **Assignee** | No |
| The PM answers the drawings card | **PM Review Result** (or **PM Resubmittal Review Result**) and a record comment on the station row. "Submittal approved" (on its way to the client) or "revisions requested" post in the job's thread, with the PM's comments. Record comment on the Job Summary row. A Teams chat to the requester | The team; the PMs (thread) | No one | Yes |

The card itself, the reminders, and what approval files are described on [Submittal Approval](/tools/approvals-process.html).

### Client Submittal and handoff

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| Epicor's client status goes to **Approved** | "Client review: approved" post in the job's thread. Record comment on the Job Summary row; the return is filled as *approval received - needs triage* | The PMs (thread); the team (comment) | No one | No |
| Epicor's client status goes to **Revise Resubmit** | "Client review: revise and resubmit" post in the job's thread. Record comment on the Job Summary row, with the return date taken from Epicor | The PMs (thread); the team (comment) | No one | Yes |
| Other Epicor client status changes | Record comment on the Job Summary row | The team | No one | No |
| **File Complete Released To Post Processing** is ticked | Nothing is sent. The Client Submittal owner tells the Post Processing row's **Assignee** in chat | The Assignee, from the Client Submittal owner | | No |
| The Vendor's upload holds the 3D model (at any station) | Record comment on the Post Processing row: "3D received". **3D Received** and **Vendor Last Return** are set. One receipt in the Vendor's thread. No review card and no Send to PM | The team (comment); the Vendor (receipt) | The row's **Assignee** | No |
| **Send to Vendor** is ticked on the Post Processing row | With no round open, the first tick only opens the round folder (record comment): add the field dimensions and tick again. That sends the "Field dimensions" message in the Vendor's Teams thread, asking them to adjust the 3D model. A Box invitation for that one folder. Record comment on the Post Processing row. **Vendor Last Released** is set | The Vendor (thread, Box); the team (comment) | No one | Yes |
| The Vendor returns the adjusted model | Record comment on the Post Processing row: "Field dimension adjustment returned". **Vendor Last Return** is set. One receipt in the Vendor's thread. No review card and no Send to PM. The External Engineering team reviews it and ticks **FD Adjustment Reviewed** | The team (comment); the Vendor (receipt) | The row's **Assignee** | No |
| Epicor shows the job released, and the tracker ticks **Released To PE** | "Post-submittal: handed off" post in the job's thread. Record comment on the Job Summary row | The PMs (thread); the team (comment) | No one | No |

### Every Monday

| Event | Where it lands | Who sees it | Mentioned | Firehose copy |
|---|---|---|---|---|
| Weekly PM job report | Email to each PM, Monday at 14:00 UTC (7 am Mountain standard time): **Waiting on you**, then **All other active jobs**, with open hold issues | Each PM, with the Package Prep owner on cc | | No |

Airtable also emails a person when they are added to a people field, such as **Package Assigned To**, **Assignee**, or an issue's **Issue Assigned To**, if they have notifications on. That email is Airtable's own, not part of this process.

---

## Where do I look for…
{: #where-to-look}

### Station owners

| I want to know | Look at |
|---|---|
| What is mine to act on | The **My To-Do** interface |
| Which station a job is in, and whose turn it is | Job Summary: **Active Station**, **Station Status**, **Who Has It** |
| Who has waited longest on the Vendor or the client | **Days With Vendor**, **Days With Client**; the **Push Vendor** and **Push Client** interfaces |
| What a send, an upload, or a PM answer did | Record comments on the station row |
| Why a tick did nothing | The newest record comment on the station row. A blocked comment means nothing was sent, and it mentions the row's Assignee |
| What changed in Epicor | Record comments on the Job Summary row, and **AUTO Sync Note** |
| A Vendor return to review | The review card in Teams Approvals, and the dated folder under `03_Return`. A return at Post Processing has no card; read the comment on the Post Processing row |
| What the Vendor has been told, and their questions | The Vendor's Teams thread for the job |
| Open questions with the PM | The Issues table; **Open Hold Issues** on Job Summary; the issue's post in EXT Engineering |
| What exactly was sent or returned | The job's `02_Sent` and `03_Return` folders. See [Box Folders and File Names](/workflows/external-engineering/box-folders.html) |

### Project Manager (PM)

You do not need the tracker. Everything you are asked to do comes to you.

| I want to know | Look at |
|---|---|
| A package or drawings waiting for my answer | Teams Approvals |
| A question that can hold a job | The issue's post in the project Team's **EXT Engineering** channel, where you are mentioned if you are on the issue. Answer in that thread |
| Where a job stands | The job's thread in **EXT Engineering**: package and drawings sent and answered, the client's return, issues, and the handoff |
| Which jobs are waiting on me this week | The Monday email |
| The client's answer | Epicor, where you record it, as on any job |

Vendor traffic, uploads, and the team's own steps are not posted to you. You see the Vendor's drawings when the team sends them for your approval.

### Core FE (the Post Processing owner)

| I want to know | Look at |
|---|---|
| That a job is ready for me | The job reads **Ready for Post-Submittal** on its Post Processing row, once the 3D and the field-dimension adjustment are done. The Client Submittal owner tells you in chat when the job is released; the tracker does not |
| Whether the 3D or the field-dimension adjustment is in | The Post Processing row's status, and its comments: "3D received" and "Field dimension adjustment returned" |
| My assignment | The engineering schedule, and **Assignee** on the job's Post Processing row |
| The Vendor's approved files | The job's `03_Return` folder. See [Box Folders and File Names](/workflows/external-engineering/box-folders.html) |
| The release | The FE to PE Releases channel and the release thread, as on any job. See [FE to PE Releases](/tools/releases-and-requests/fe-to-pe-releases.html) |

### Managing FE

| I want to know | Look at |
|---|---|
| Which jobs need a Post Processing owner | Post Processing rows that read **Ready for Post-Submittal**, or are nearing it on Job Summary |
| When a job's work is due | The job's PE start date on Job Summary, from Epicor, and **Days Before PE Start Deadline** on the Post Processing row |
| Who has each job | **Assignee** on the Post Processing row, which fills from the engineering schedule's Dash Engineer. The schedule takes the person from the job's assignee in Epicor at each calibration |

---

## The Firehose copy
{: #firehose}

A silent copy of some events is kept in the job's thread in **Engineering Bot - Firehose**, for the record: a send to the Vendor, a single-PDF upload, a package or drawings sent to the PM and the PM's answer, a revise and resubmit return, and a change of Epicor site. Nothing there mentions anyone. PMs cannot see that channel, and nobody needs to watch it. Everything in it is also on the tracker row or in the job's thread.

If a message you expect does not arrive, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).
