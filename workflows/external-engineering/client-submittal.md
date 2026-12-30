---
layout: default
title: Client Submittal and Revisions
permalink: /workflows/external-engineering/client-submittal.html
parent: External Engineering
grand_parent: Workflows
nav_order: 4
corpus_tags: [general, fe-submittal, pm]
---

# Client Submittal and Revisions

> **Related**: [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) | [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | [Submittal Approval](/tools/approvals-process.html) | [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html) | [Revision History](/standards/rhino-drafting/revision-history.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-12-22.*

The Client Submittal station is the client round on an External Engineering job: out to the client, back from the client, the Vendor's revisions, and the PM's review of each resubmittal. It starts when the PM approves the Vendor's drawings on [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html). It ends when the client has approved the drawings, the Client Submittal owner ticks **File Complete Released To Post Processing**, and the job moves to [Post Processing](/workflows/external-engineering/post-processing.html). The release does not wait on the 3D model or the field dimensions; [Post Processing](/workflows/external-engineering/post-processing.html) tracks those.

You work from the job's Client Submittal row in the External Engineering Tracker. Set the inputs (dates, boxes, choices), never the status. The tracker works out the status within about a minute, and a status changed by hand is changed back.

## Who does what

| Who | What they do on this station |
|---|---|
| **Client Submittal owner** | Watches for the client's return, chooses how the client returned it, opens and marks up each Vendor round, ticks **Send to Vendor**, reviews the Vendor's revision, ticks **Send to PM**, and releases the job to Post Processing |
| **Project Advisor** | Signs the resubmittal's approval card before the PM |
| **Project Manager (PM)** | Signs the approval card last, sends the set to the client, records the client's answer in Epicor, and files the client's markups in the job's `02_Returned` folder |
| **Vendor** | Reworks the drawings and returns them through the Box File Request |
| **Client** | Reviews the submittal and returns it |

Once a job has left Package Prep, the Client Submittal owner takes over the Package Prep owner's follow-up work on it: issues for the PM, material questions, and spec changes. Issues work the same at every station; see [Package Prep](/workflows/external-engineering/package-prep.html#how-to-raise-an-issue). An issue posts in the project Team's **EXT Engineering** channel, and the job's thread there gets a pointer to it.

## Statuses on the Client Submittal row

| Status | Whose turn | What it means |
|---|---|---|
| Waiting for initial vendor draw | Waiting | The PM has not approved the Vendor's first drawings yet |
| Out to client | Client | The submittal is with the client |
| Back from client | Client Submittal owner | The client's return is newer than the send |
| Vendor working revisions | Vendor | Sent to the Vendor after the client's return |
| Vendor working - Open inquiry | Client Submittal owner | The same, with **Open Vendor Inquiry** ticked |
| Returned from vendor | Client Submittal owner | The Vendor's revision is newer than the send to the Vendor |
| Submitted to PM | PM | A resubmittal is waiting on the approval chain |
| PM revisions - Back for review | Client Submittal owner | The Project Advisor or the PM rejected the resubmittal |
| Held for Issue | PM | An open issue with **Hold Job** ticked |
| Released to post processing | Done | **File Complete Released To Post Processing** is ticked. The job is released on the drawing alone |

## How do I send the first submittal to the client?
{: #first-submittal}

There is nothing to tick on the Client Submittal row for the first send.

1. **PM:** approves the Vendor's drawings on the approval card that the Initial Vendor Draw owner's **Send to PM** raised. That approval is the "sent to client" moment.
   - The tracker stamps **Client Submittal Last Sent**, sets the revision to *original submittal*, and the status becomes **Out to client**.
   - The approved package is copied to `01_Outgoing` in the job's submittal folder, and Epicor goes to Submitted.
2. **PM:** sends the set to the client, as on any submittal. See [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html).
3. **Client Submittal owner:** waits for the client. **Days With Client** counts on the row.

## How do I record the client's return?
{: #client-return}

The PM records the client's answer in Epicor, as on any job, and files the client's markups in `02_Returned` in the job's submittal folder under `03_OUTGOING_Submittals`. The tracker's Epicor feed reads Epicor hourly on weekdays and fills some returns for you.

| What Epicor shows | What the tracker does | What the Client Submittal owner does |
|---|---|---|
| **Approved** | Fills **Client Submittal Last Return** and sets **Last Returned By Client As** to *approval received - needs triage*, when both are empty. A comment on the Job Summary row says so | Classify it (below). **Send to Vendor** is refused until you do |
| **Revise Resubmit** | Fills **Client Submittal Last Return** with the moment Epicor's status changed (read from Epicor's change log) and **Last Returned By Client As** with *revise and resubmit*. A comment on the Job Summary row says so. If the change log cannot be read, the time the feed saw the change stands in, and the comment says that too | Check the entry, then open a round (below) |
| Anything else, or nothing yet | Nothing | Enter **Client Submittal Last Return** and **Last Returned By Client As** yourself, from the markups the PM filed |

The feed never overwrites what the team entered. It fills nothing when the tracker has no client send, or when a return is already entered after the send.

### Classify an approval that needs triage
{: #triage}

Epicor's Approved does not say whether the client had notes, so the feed never calls it approved. Open the client's return in `02_Returned` and set **Last Returned By Client As** to the real answer:

- *approved*: the client approved with no changes.
- *approved as noted*: the client approved with notes that go back to the Vendor.
- *revise and resubmit*: the client wants the set revised and sent again.

## How a client return branches
{: #how-a-client-return-branches}

```mermaid
flowchart TD
    A["Out to client"] --> B{"Epicor shows Approved?"}
    B -- "Yes" --> C["Feed sets 'approval received - needs triage'"]
    B -- "No" --> D["Owner enters the return by hand<br/>(revise and resubmit is filled by the feed)"]
    C --> E{"Owner sets Last Returned By Client As"}
    D --> E
    E -- "approved" --> L["Tick File Complete Released<br/>To Post Processing"]
    E -- "approved as noted" --> G["Next Sent folder opens (AAN)<br/>with the Vendor's latest return<br/>and the client's newest PDF"]
    E -- "revise and resubmit" --> H["Next Sent folder opens<br/>with the Vendor's latest return<br/>and the client's newest PDF"]
    G --> I["Owner marks up the open Sent folder,<br/>then ticks Send to Vendor"]
    H --> I
    I --> M["Vendor returns the revision.<br/>Owner reviews it, then Send to PM"]
```

### Approved
{: #approved}

When the client approves the 2D drawings with no changes, the Client Submittal is finished. The 3D model and the field dimensions are not part of this station; the Vendor's 3D model and the field-dimension adjustment are tracked on the job's Post Processing row (see [Post Processing](/workflows/external-engineering/post-processing.html#steps)).

1. **Client Submittal owner:** set **Last Returned By Client As** to *approved* (or choose it from [triage](#triage)).
2. **Client Submittal owner:** [release the job to Post Processing](#release).

### Approved as noted
{: #approved-as-noted}

1. **Client Submittal owner:** set **Last Returned By Client As** to *approved as noted* (or choose it from triage).
   - The next Sent folder opens under `02_Sent`, named with `AAN` (see [Box Folders and File Names](/workflows/external-engineering/box-folders.html)). The Vendor's latest return is copied into it.
   - The newest PDF in `02_Returned` of the job's submittal folder (the client's markup) is copied to the root of the new Sent folder.
   - A comment on the row gives the folder link and names the PDF it took (the newest, when there are several). If it found none, the comment says so: add the client's markup to the folder by hand.
2. **Client Submittal owner:** check the markup in the folder, then [send it to the Vendor](#send-to-vendor).
3. **Client Submittal owner:** when the revision comes back and you have reviewed it, tick **Send to PM**. The client has already approved, so it goes as a [record copy](#record-copy).

Opening the folder does not invite the Vendor or post to them. Nothing reaches the Vendor until **Send to Vendor**.

### Revise and resubmit
{: #revise-and-resubmit}

1. **The tracker fills the return** when the PM records Revise Resubmit in Epicor. The Epicor feed sets **Client Submittal Last Return** from Epicor's change log and **Last Returned By Client As** to *revise and resubmit*, and the status becomes **Back from client**. A copy of the notice goes to the job's record thread. If Epicor was not updated, enter both fields yourself.
2. **The next Sent folder opens by itself.** Once the row reads *revise and resubmit* and **Back from client**, the next round opens under `02_Sent` with the ordinary `R`/`r` name. The Vendor's latest return is copied into it, and the newest PDF in `02_Returned` of the job's submittal folder (the client's markup) is copied to its root. A comment on the row gives the folder link and names the PDF it took, or says none was found: then add the markup by hand.
   - If a Sent round is already waiting on the Vendor, nothing new opens, and the comment says so.
3. **Client Submittal owner:** check the markup in the folder, then [send it to the Vendor](#send-to-vendor).

Opening the folder does not invite the Vendor or post to them. Nothing reaches the Vendor until **Send to Vendor**.

### Revise for Record
{: #revise-for-record}

A return marked Revise for Record is a revision like any other. The reissued document is marked **FOR RECORD**, and the job's Epicor status goes to Approved. See [Revision History](/standards/rhino-drafting/revision-history.html).

The tracker has no Revise for Record choice. Because Epicor shows Approved, the feed marks the row *approval received - needs triage*.

1. **Client Submittal owner:** set **Last Returned By Client As** to *approved as noted*. The next Sent folder opens as for any [approved as noted](#approved-as-noted) return, with the Vendor's latest return and the client's markup.
2. **Client Submittal owner:** [send it to the Vendor](#send-to-vendor), review the revision, and send it to the PM as a [record copy](#record-copy).

## How do I send revisions to the Vendor?
{: #send-to-vendor}

**Send to Vendor** reads the job's state, so the same tick does different things. Read **Job Round State** on the row before you tick (see [the job's latest round](#job-round)). It shares the round that is already open. Otherwise it stops and says what to do first.

1. **Client Submittal owner:** mark the files up in the open Sent folder under `02_Sent`. There is no "confirmed" box.
2. **Client Submittal owner:** tick **Send to Vendor** on the Client Submittal row. The box unticks itself.
3. What happens:
   - The tracker checks the Vendor's Teams channel and Box contacts and the job's package link.
   - The Vendor's contacts are invited to view that Sent folder only.
   - The Vendor's Teams thread gets a post with the folder link, the due date when the station has one, and how to return the drawings through the Box File Request.
   - **Vendor Revisions Last Released** is stamped, never earlier than the client's return, and a comment on the row says what was sent.
   - The status becomes **Vendor working revisions**.
4. **Client Submittal owner:** read the comment on the row before you tick again. A comment that says the send was blocked means nothing was sent.

If the Vendor asks a question while they have the file, tick **Open Vendor Inquiry** and answer in their thread, as on [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html). Untick it when it is answered.

### When Send to Vendor refuses
{: #send-to-vendor-refusals}

A refusal is a comment on the Client Submittal row, and the comment names the row's Assignee. Nothing is sent.

| The comment says | Why | What to do |
|---|---|---|
| Choose how the client returned it first | **Last Returned By Client As** is still *approval received - needs triage* | [Classify the approval](#triage), then tick again |
| The client has already returned this job and no Sent round is open | The client has returned the job, and `02_Sent` has no Sent round named the current way (an older job). The initial package is not what the Vendor needs next, so it is not copied | For *approved as noted*, the round opens when you set the choice. For *revise and resubmit*, it opens when the row reads *revise and resubmit* and **Back from client**. Then tick again |
| The latest return is already in | Every Sent round already has its return from the Vendor | Before a client return: reject that return on its card to open the next round, or tick **Send to PM** if the drawings are ready. After a client return, the round opens by itself; see [how a client return branches](#how-a-client-return-branches) |
| Blocked — nothing was sent to the vendor (another reason) | A check failed (the Vendor's setup or the package link). The comment gives the reason | Fix what it names and tick again |

## What is the job's latest round?
{: #job-round}

The job's round is recorded once, on the Job Summary row, and is never cleared. The flows fill these fields. Do not edit them.

| Field | What it says |
|---|---|
| **Latest Round** | The newest Sent round, for example *R1 r3* or *AAN r3* |
| **Latest Round Link** | The Box folder |
| **Latest Round Opened** | When it opened |
| **Latest Round Station** | Initial Vendor Draw or Client Submittal |
| **Round State** | *Staging*, *Sent*, *Returned*, or *Closed* |

The Initial Vendor Draw and Client Submittal rows show the same facts as **Job Latest Round**, **Job Round State**, and **Job Round Folder**. Read **Job Round State** before you tick **Send to Vendor**:

- **Staging:** the round is open and not shared. The tick shares it.
- **Sent:** the Vendor has it. Do not tick again.
- **Returned:** the Vendor's return is in. Review it, then **Send to PM**.
- **Closed:** the round has gone on to the PM or the client. A tick stops and says so.

Jobs whose earlier rounds were folders made by hand show no round until their next one.

## How do I review the Vendor's revision?
{: #vendor-revision}

1. **Vendor:** returns the revision through the Box File Request.
   - The files are filed in a dated folder under `03_Return`, **Vendor Revisions Last Return** is stamped, and the status becomes **Returned from vendor**.
   - The Client Submittal owner gets a comment on the row and one approval card that links the returned folder.
   - The tracker also reads the return for a 3D model, in the loose files and inside each zip. A return that holds one sets **3D Received** on the job's Post Processing row, and the model is reviewed there.
2. **Client Submittal owner:** review the drawings and answer the card.
   - **Reject:** the return is copied into `02_Sent` as the next round, and a comment gives the link. Mark it up, then [send it to the Vendor](#send-to-vendor). Any answer other than Approve does the same.
   - **Approve:** the drawings are ready for the PM. No new Sent folder opens. Go to [Send to PM](#send-to-pm).

## How do I send a resubmittal to the PM?
{: #send-to-pm}

### Record copy after client approval
{: #record-copy}

Once the client has returned *approved* or *approved as noted*, **Send to PM** files the latest drawings for the PM and raises **no approval request**.

- The PM is told in the job's thread. There is nothing for them to answer.
- No Revision Note or Submittal task is needed, and the project needs a PM in the tracker.
- The client revision does not step up, and the row does not go to *Submitted to PM* or *Out to client*.
- Next, tick **File Complete Released To Post Processing** to [release the job](#release). A second tick of **Send to PM** is refused: there is nothing more to send.

### A resubmittal for approval

1. **Client Submittal owner:** before you tick, check that:
   - the row has an **Assignee** (the plot author);
   - a **Revision Note** is filled in, when the revision is 1 or more;
   - the newest upload day of the round has exactly one PDF.
2. **Client Submittal owner:** tick **Send to PM** on the Client Submittal row.
3. What happens:
   - A submittal approval request is made in Releases & Requests for the job's Submittal task, with the Revision Note and the client revision.
   - The cover, title sheet, and schedules are put in front of the Vendor's PDF, and the package is filed in `00_Internal_Review` in the job's submittal folder.
   - Epicor goes to Internal Review.
   - The approval cards go out one at a time: the Project Advisor first, the project's PM last. The tracker's PMs are named as Reviewers. A rejection at any step ends the chain. Reminders go out on working days.
   - **PM Resubmittal Last Sent** is stamped, and the status becomes **Submitted to PM**.
4. **PM approves:**
   - The package is copied to `01_Outgoing`, and Epicor goes to Resubmitted.
   - The tracker stamps **Client Submittal Last Sent**, steps the client revision up one, and the status becomes **Out to client**.
   - The PM sends the set to the client. Go back to [the client's return](#client-return).
5. **Project Advisor or PM rejects:**
   - **PM Resubmittal Review Result** becomes *Revisions Requested*, with the comments on the row. The status becomes **PM revisions - Back for review**.
   - The next Sent folder opens by itself from the Vendor's return, unless a round is already waiting on the Vendor.
   - **Client Submittal owner:** mark up the PM's comments in that folder and [send it to the Vendor](#send-to-vendor).

How to read and answer the card, and what it files, are on [Submittal Approval](/tools/approvals-process.html) and [Submittal Review Cycle](/workflows/fabrication-engineer/submittal-review.html). A newer request for the same submittal replaces a card that is still open.

### When Send to PM refuses
{: #send-to-pm-refusals}

A refusal is a comment on the row, "Blocked — nothing was sent to the PM", with the reasons.

| Reason | What to do |
|---|---|
| Several PDFs on the newest upload day | Ask the Vendor for one combined PDF. Or combine them yourself: put the combined PDF in that day's returned folder, and move the original PDFs into a subfolder of it or add `_superseded_` to their names. Only PDFs directly in that folder are counted, and a name containing `_superseded_` is ignored. Then tick again |
| No Revision Note | Fill in **Revision Note** and tick again |
| No Assignee | Set **Assignee** and tick again |
| The job is not in the engineering schedule yet | Wait until its Submittal task is scheduled, then tick again |
| The project has no PMs in the tracker (record copy only) | Add the project's PMs and tick again |
| Nothing new from the Vendor since the last send | Wait for the Vendor's revision, or open a round and send it to the Vendor |

## Epicor submittal statuses
{: #epicor-statuses}

| Code | Epicor label | Set by |
|---|---|---|
| IR | Internal Review | Raising the approval request, when the job was blank, Not Submitted, or Revise Resubmit |
| FS | Submitted | The PM's approval of a first submittal |
| RS | Resubmitted | The PM's approval when the job was Revise Resubmit |
| RR | Revise Resubmit | The PM, recording the client's answer. The feed fills the return from it |
| AP | Approved | The PM, recording the client's approval. The feed marks it *approval received - needs triage* |
| IN | N/A | Client approval does not apply. The approval request leaves it as it is |

A job already further along is left as it is. A rejection does not change Epicor. A project whose name contains the word CMG is left unchanged.

## How do I release the job to Post Processing?
{: #release}

1. **Client Submittal owner:** when the client has approved, tick **File Complete Released To Post Processing**. The release does not wait on the 3D model or the field dimensions.
   - The client revision becomes *complete*, the status becomes **Released to post processing**, and the Post Processing row moves on from **Waiting for submittal release**. It reads **Ready for Post-Submittal** only once the 3D and the field-dimension adjustment are done there.
2. **Client Submittal owner:** tell the Post Processing row's Assignee that the job is released. The Assignee fills from the engineering schedule when the Managing FE assigns the post-submittal task. See [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html).

The job's thread in the project Team's **EXT Engineering** channel carries the outward events of this station: the submittal sent and answered, the client's return, and the handoff to core FE.

If a step does not happen as described, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).
