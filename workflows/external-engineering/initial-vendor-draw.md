---
layout: default
title: Initial Vendor Draw
permalink: /workflows/external-engineering/initial-vendor-draw.html
parent: External Engineering
grand_parent: Workflows
nav_order: 3
corpus_tags: [general]
---

# Initial Vendor Draw

> **Related**: [External Engineering](/workflows/external-engineering/) | [Package Prep](/workflows/external-engineering/package-prep.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | [Notifications and Where to Look](/workflows/external-engineering/notifications.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-12-22.*

Initial Vendor Draw is the second station. The Initial Vendor Draw owner sends the approved package to the Vendor, reviews what the Vendor returns, and sends the drawings to the PM for internal review. The station is done when the PM approves the drawings. That approval is the moment the submittal goes to the client, and the job moves to [Client Submittal](/workflows/external-engineering/client-submittal.html).

Work from the job's **Initial Vendor Draw** row in the External Engineering Tracker.

| Who | Does what at this station |
|---|---|
| **Initial Vendor Draw owner** | Sends the package to the Vendor, answers the Vendor's questions, reviews each return, sends the drawings to the PM |
| **Vendor** | Draws the job and returns the files through the Box File Request |
| **Project Manager (PM)** | Reviews the drawings and approves them or asks for revisions |

The station arrives when Package Prep is **Package complete**. Its status is then **Queue to handoff to vendor**.

---

## How do I send the package to the Vendor?
{: #how-to-send-to-vendor}

1. **Initial Vendor Draw owner:** pick up the job when its status is **Queue to handoff to vendor**. Set **Assignee** if it is not you.
2. **Initial Vendor Draw owner:** tick **Send to Vendor** on the Initial Vendor Draw row. The box unticks itself.
3. **The tracker checks the job.** The package folder must have files, and the Vendor must have a Teams team and Box contacts on file in the Vendors table.
4. **If it is sent:**
   - The package is copied from `01_Initial` into a new dated folder under `02_Sent`, the round folder for this send. The first one is named `<job>_R0_<date>_r0`.
   - The Vendor's Box contacts are invited to view that one folder. They cannot see `01_Initial` or any other round.
   - The Vendor's Teams thread for the job gets a post with the package, the due date when the station has a target, a link to the folder, and how to return the drawings through the Box File Request.
   - **1st Draw Vendor Last Released** is stamped, and a comment on the row says what was sent and where. If open issues hold the job, the comment lists them. They do not block the send.
   - The status becomes **Vendor working**. **Days With Vendor** starts counting.
5. **If it is blocked:** a record comment on the row says "Blocked — nothing was sent to the vendor" with the reason, and mentions the row's **Assignee**. Fix it and tick again.

**Ticking again before the Vendor returns anything** shares the same round folder again. Nothing new is copied from `01_Initial`. The Vendor is invited again, their thread gets the post again, and the release date is stamped again.

**Ticking after a return is already filed** stops with a blocked comment. Answer the return first: reject it to open the next round, or send the drawings to the PM.

Wait a minute after a tick for the status to catch up. Do not tick twice. Read the comment: a blocked comment means nothing was sent.

---

## What do I do when the Vendor has a question?
{: #vendor-questions}

A Vendor's question is not an issue. Nothing holds, and the Vendor keeps working.

1. **Vendor:** asks in their Teams thread for the job.
2. **Initial Vendor Draw owner:** tick **Open Vendor Inquiry** on the row, and answer in the Vendor's thread.
   - The status becomes **Vendor working - Open inquiry**, and the job shows on your to-do.
3. **Initial Vendor Draw owner:** untick **Open Vendor Inquiry** when it is answered.

A question that needs the PM is an issue. See [Package Prep](/workflows/external-engineering/package-prep.html#how-to-raise-an-issue).

---

## What happens when the Vendor uploads?
{: #vendor-uploads}

Vendors return files **only** through the Box File Request linked in their release post. The form asks for the Project ID and the Job Number. Files posted in Teams are not filed.

1. **Vendor:** uploads the drawings. Vendors do not work in Rhino. A return is usually Autodesk Inventor files and a flattened PDF.
2. **The upload is filed.** The tracker waits for the rest of the batch, then files every file into a dated return folder under the job's `03_Return`, one folder per upload day. The folder name matches the round it answers.

   | File | Filed as |
   |---|---|
   | PDF | `Submittal_<n>.pdf`, the next free number in that folder |
   | Archive (`.zip`, `.7z`, `.rar`) and other files | `Files_<n>.<ext>` |
   | Inventor and Revit files | The Vendor's own name, because assemblies find their parts by file name |

   A re-upload takes the next number. The Vendor's original file name is kept in the file's Box description. Nothing inside an archive is renamed.
3. **A single PDF gets front matter at intake.** When the batch holds exactly one PDF, the cover, title sheet, and schedules are added in front of it, saved as a new Box version of `Submittal_<n>.pdf`. You review a PDF that already has front matter. If front matter could not be added, the original stays filed and the comment says so.
4. **The return is recorded.** **1st Draw Vendor Last Return** is stamped, one comment is posted on the row, and the Vendor gets one receipt in their thread. The status becomes **Returned from vendor**.
5. **One review card goes to the Initial Vendor Draw owner** in Teams for the batch. It links the return folder. For a single PDF it notes the front matter and gives the number of findings.

| The batch holds | The comment says |
|---|---|
| One PDF | Vendor PDF received, with the round and a link |
| Several PDFs | The PDFs by name. Only one PDF can go to the PM, so they need combining first. Front matter is not added |
| Files but no PDF | Native files, no PDF yet, with the files listed. Ask the Vendor for the PDF |
| A file type it does not recognize | The original name, the filed name, and the folder |

**Several PDFs in one return.** Vendors often send one PDF per fixture. They are kept and not joined. Before you send to the PM, do one of these:

- Ask the Vendor for one combined PDF.
- Combine them yourself. Put the combined PDF in that upload day's return folder, and move the original PDFs into a subfolder of it, or add `_superseded_` to their names.

Send to PM counts only the PDFs directly in the newest upload day's folder, ignores names containing `_superseded_`, and counts identical copies once.

Extract zips outside Box Drive, on a short local folder such as `C:\EXT\<job>\`. Inventor zips nest deeply and can pass the Windows path limit inside Box Drive.

If an upload is not filed, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).

---

## How do I review the Vendor's return?
{: #how-to-review}

Answer the review card that came with the return. Your review is the step before the PM. There is no separate preliminary approval.

**Reject** when the Vendor has more to do.

1. **Initial Vendor Draw owner:** reject the card.
   - The return is copied into the next round folder under `02_Sent`, with the round number one higher. A comment on the row links it. The Vendor is not told yet.
2. **Initial Vendor Draw owner:** mark the files up in that new round folder.
3. **Initial Vendor Draw owner:** tick **Send to Vendor**. The tick shares the folder with the Vendor and posts to their thread, as in the first send.
   - The status becomes **Vendor working** again.

Any answer on the card other than Approve opens the next round the same way.

**Approve** when the drawings are ready for the PM.

1. **Initial Vendor Draw owner:** approve the card. No new round folder is made.
   - A comment on the row says to tick **Send to PM**.

Round folders keep their own numbers, and each send and each upload day has one. You need the names only to find a round. See [Box Folders and File Names](/workflows/external-engineering/box-folders.html).

---

## How do I send the drawings to the PM?
{: #how-to-send-to-pm}

1. **Initial Vendor Draw owner:** tick **Send to PM** on the Initial Vendor Draw row. The box unticks itself.
2. **The tracker checks the row.** It needs:
   - a Vendor return newer than any earlier send to the PM;
   - exactly one PDF on the latest upload day of the latest round;
   - the job's Submittal task in the engineering schedule;
   - an **Assignee** on the row.
3. **If it is sent:**
   - The PDF from the latest upload day is used. An earlier upload day of the same round is left behind, and the comment names the file sent and the file left.
   - The cover, title sheet, and schedules are added in front, and the review file is saved in the job's `03_OUTGOING_Submittals` scope folder, in `00_Internal_Review`.
   - A Teams approval goes out, the same card as an internal submittal: the Project Advisor signs first, then the project's Epicor PM. The tracker's PMs are named as Reviewers. See [Approvals Process](/tools/approvals-process.html).
   - **PM Submittal Last Sent** is stamped, and the status becomes **Submitted to PM**.
   - The job's thread in EXT Engineering gets a "submittal sent" post.
4. **If it is blocked:** a record comment on the row says nothing was sent and lists the reasons, and mentions the row's **Assignee**.
   - Several PDFs: combine them as described above, then tick again.
   - **The job is not in the engineering schedule yet:** nothing needs fixing. A new job reaches the schedule at the next schedule update. Tick **Send to PM** again after that.
   - Anything else: fix what the comment lists, then tick again.

Open issues are listed in the comment. They do not block the send. A newer send for the same job replaces a card still waiting. The PM answers the new one.

A date typed by hand into **PM Submittal Last Sent** records a send and raises no card. Use the tick.

---

## What happens when the PM answers?
{: #pm-answer}

The answer is written to **PM Review Result** on the row, with a comment that names who decided. The job's thread in EXT Engineering gets the answer and the PM's comments.

**The PM approves.**

1. **PM Review Result** becomes *Approved*. The status becomes **PM approved - Complete**.
2. The review file is copied to `01_Outgoing`. The PM sends the set to the client and handles the submittal in Epicor.
3. The job's Client Submittal row is stamped as sent, with revision *original submittal*. Its status becomes **Out to client**.

The PM's approval is the "sent to client" moment. The Initial Vendor Draw owner does nothing more on this row. The job continues in [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html).

**The PM requests revisions.**

1. **PM Review Result** becomes *Revisions Requested*, and the PM's comments are on the row. Nothing is copied to `01_Outgoing`, and Epicor is left as it is.
2. The status becomes **PM revisions - Back for review**.
3. The next round folder under `02_Sent` opens by itself from the Vendor's return, unless one is already waiting on the Vendor.
4. **Initial Vendor Draw owner:** mark up the PM's comments in that folder, then tick **Send to Vendor**. The Vendor's next return comes back through the same review and Send to PM steps.

If a card does not arrive or a send stops when you expect it to go, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).
