---
layout: default
title: Troubleshooting
permalink: /workflows/external-engineering/troubleshooting.html
parent: External Engineering
grand_parent: Workflows
nav_order: 9
corpus_tags: [general]
---

# Troubleshooting

> **Related**: [External Engineering](/workflows/external-engineering/) | [Package Prep](/workflows/external-engineering/package-prep.html) | [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | [Notifications and Where to Look](/workflows/external-engineering/notifications.html)

*Current as of 2026-12-22.*

Tool and process failures on External Engineering jobs, by what you see. Each entry says why it happens and what to do. For everyday gotchas, see [Common Mistakes](/reference/common-mistakes.html).

Start with the record comments. Every send, refusal, and upload leaves a comment on the station row, and Epicor changes leave one on the Job Summary row. A comment that starts with **Blocked** or **Failed** means nothing was sent.

---

## Why doesn't a job appear in the tracker?
{: #job-not-in-tracker}

**What you see:** a job assigned to External Engineering in Epicor has no row in the External Engineering Tracker.

**Why:** the Epicor feed adds a job only when it is a parent job marked **external drafting** and is not closed. A manufacturing job (`####.M.` or `####.W.`) is never added. An engineering dot release is. The feed runs hourly on weekdays, from 6:30 am to 7:30 pm Eastern, so a job set late on Friday arrives on Monday.

**What to do:**

1. Check that the job's header is marked external drafting in Epicor. The mark is set by hand, so a job nobody has marked never appears. If it is not marked, ask the PM, or the Epicor contact under [Getting Help](#getting-help), to mark it.
2. Wait for the next hourly run.
3. If it still does not appear, type the job number into a new Job Summary row. The tracker makes its station rows, and the feed takes the job over on its next run.

Never clear and retype a job number on an existing row. That makes a second set of station rows.

**If the job is there but has no Package Link:** the job's Box folder could not be made yet. **AUTO Folder Note** on the Package Prep row says why. The feed tries again on its next run.

See [How a job arrives](/workflows/external-engineering/package-prep.html#how-a-job-arrives).

---

## Why does a job show Needs review or Completed?
{: #needs-review-or-completed}

**What you see:** **AUTO Sync State** on the Job Summary row reads *Needs review* or *Completed* on a job you are still working. A record comment on the Job Summary row gives the reason.

| The comment says | Why | What to do |
|---|---|---|
| The job is closed in Epicor. The job is marked Completed | The job was closed in Epicor | If it should be open, ask the PM. A job closed at one site and re-created at the other goes back to Active by itself |
| A manufacturing job is not tracked. The job is marked Completed | The job number is `####.M.` or `####.W.` | Nothing. Manufacturing jobs are not External Engineering jobs |
| The job is marked Completed after you linked the Cancelled vendor | **Cancelled** was linked as the Vendor on Job Summary. Nothing changes in Epicor | If that was a mistake, link the right Vendor and ask the IT/ERP Administrator or the Director of Technology to set the job back to Active |
| No longer marked as external drafting in Epicor. The job is marked Needs review | The mark was removed from the job's header in Epicor and the job was not released | Check the job's external drafting mark in Epicor. If the job is still External Engineering, have the mark set back. If not, mark the job Completed |
| Epicor has this job open again and it is not marked as external drafting | The marked copy was closed, and the open copy at the other site is not marked | Mark the open job as external drafting in Epicor if it is still External Engineering, or mark the job Completed |
| AUTO Sync Note reads "No vendor linked yet" | A job was marked in Epicor and no one has linked a Vendor on Job Summary yet | The External Engineering team links the Vendor. The note clears by itself |
| AUTO Sync Note reads "Not marked as external drafting in Epicor" | The job was made by hand in the tracker and Epicor does not mark it | If it is External Engineering, ask the Epicor contact to mark the job. If not, mark it Completed |

A job that leaves EXT after it was released in Epicor is marked *Completed*, not *Needs review*. A job the feed first sees already released is created as *Completed*, with **Released To PE** ticked on Post Processing.

---

## Why was a send refused?
{: #send-refused}

A refused send is a record comment on the station row, beginning **Blocked — nothing was sent**, with one sentence for each reason and a **Next** line that mentions the row's Assignee. Fix every reason it lists, then tick the box again. The box unticks itself, so it can always be ticked again.

### Send to Vendor refusals
{: #send-to-vendor-refused}

The comment begins **Blocked — nothing was sent to the vendor**. The reasons it can give:

| The comment says | What to do |
|---|---|
| This row is not linked to a job | Link the station row to its Job Summary row. If the link is missing on a job the tracker made, contact the IT/ERP Administrator or the Director of Technology |
| The job has no Package Link (its Box folder could not be set up) | Check **AUTO Folder Note** on the Package Prep row. See [no Package Link](#job-not-in-tracker) |
| Box could not open the Package Link. It must be a Box shared link or folder link | Put a working Box link to the package folder in **Package Link** |
| The job's Working folder in Box is empty. Build the package there first | Build the package in `01_Initial` (or `01_Working` on an older job) |
| The Package Link opens the whole job folder. Point it at the job's Working folder | Change **Package Link** to the `01_Initial` (or `01_Working`) folder |
| The job's Box folder could not be checked (...) | Tick again in a few minutes. If it repeats, contact the IT/ERP Administrator or the Director of Technology |
| The job has no vendor | Link the Vendor on the Job Summary row |
| *(Vendor)* has no Vendor Team ID | Fill in the Vendor's **Vendor Team ID** in the Vendors table |
| *(Vendor)* has no Box Contact Emails, so nobody there could open the package | Fill in the Vendor's **Box Contact Emails** in the Vendors table |
| Epicor shows the client approved, but nobody has said how the client returned it yet | Set **Last Returned By Client As** to *approved*, *approved as noted*, or *revise and resubmit*. See [Classify an approval](/workflows/external-engineering/client-submittal.html#triage) |
| The client has already returned this job and no Sent round is open | Open the next round first: set *approved as noted* or reject the Vendor's return. For *revise and resubmit*, see [No Sent round opened](#no-round-after-client-return) |
| The latest return is already in. Reject it to open the next round in Sent, or tick Send to PM if the drawings are ready | Nothing is owed by the Vendor and no round is open, so there is nothing to send. Answer the Vendor's return card. Reject opens the next round; approve, then tick **Send to PM** |
| The round could not be named from the job and its revision | The Client Submittal revision is *complete* or not set. Check the Client Submittal row. If it looks right, contact the IT/ERP Administrator or the Director of Technology |

Other Send to Vendor comments:

| The comment says | Why | What to do |
|---|---|---|
| **Blocked** — Box did not let the vendor into the package folder, so the vendor was not told. Box says outside collaboration is not allowed on that folder | Box refused an outside collaborator on that folder | Ask IT to allow outside collaborators on the EXT packages folder, then tick **Send to Vendor** again |
| **Blocked** — Box did not let the vendor into the package folder ... Box refused the invitation (...) | An address in the Vendor's Box contacts was refused | Check the Vendor's **Box Contact Emails**, then tick again |
| **Needs attention** — the vendor was not told in Teams | The round was shared, but the post to the Vendor's thread could not be made | Fix the Vendor's Teams details in the Vendors table, and tell the Vendor directly this time |
| **Needs attention** on a sent comment: items in the package will pass the 260-character Windows path limit | The package was sent, but some paths are too long for Box Drive to sync | Shorten or flatten the package folders, then tick **Send to Vendor** again. See [Path length](/workflows/external-engineering/box-folders.html#path-length) |

See [Send to Vendor on Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html#how-to-send-to-vendor) and [on Client Submittal](/workflows/external-engineering/client-submittal.html#send-to-vendor-refusals).

### Send to PM refusals
{: #send-to-pm-refused}

The comment begins **Blocked — nothing was sent to the PM**.

**On Initial Vendor Draw and Client Submittal:**

| The comment says | What to do |
|---|---|
| Nothing has come back from the vendor yet (no Last Return date) | Wait for the Vendor's upload. If they uploaded and nothing was filed, see [Why wasn't an upload filed?](#upload-not-filed) |
| Nothing new has come back from the vendor since the last send to the PM | The PM already has this return. Wait for the Vendor's next return |
| The vendor's return is older than the last release | Revisions were sent to the Vendor after their last return. Wait for the revision |
| There is no PDF in the latest return folder | The newest upload day has no PDF. Ask the Vendor for the PDF |
| There are *N* PDFs in the latest return (...), and only one can go to the PM | Ask the Vendor for one combined PDF, or combine them yourself. See [Several PDFs in a return](#several-pdfs) |
| There is no 03_Returned folder for this job yet | Nothing has been filed for the job. Check that the Vendor used the File Request |
| The job's Box folder could not be found or made | Check **AUTO Folder Note** on Package Prep. If it repeats, contact the IT/ERP Administrator or the Director of Technology |
| The Client Submittal revision is complete or not recognised | The client round is over. Nothing goes to the PM after **File Complete Released To Post Processing** |
| The Revision Note is empty (what changed since the client's comments) | Fill in **Revision Note** on the Client Submittal row |
| The job has no Submittal task in the engineering schedule yet | A new job: nothing to fix. Tick **Send to PM** again after the next engineering schedule update |
| The job has tasks in the engineering schedule but no Submittal task, so its Submittal operation may be missing or renamed in Epicor | Nothing to fix in the tracker, and waiting will not clear it. Tell the IT/ERP Administrator or the Director of Technology. The job's first operation in Epicor needs to be named Submittal. Once it is, the Submittal task appears within the hour and **Send to PM** can be ticked again |
| There is nobody to name as the author: no Assignee here, no Package Assigned To on Package Prep and no default | Set **Assignee** on the row |
| The project has no Project Manager in the tracker | Add the project's PMs to the project in the tracker. On the drawing stations this blocks only a [record copy](/workflows/external-engineering/client-submittal.html#record-copy) |

**On Package Prep:**

| The comment says | What to do |
|---|---|
| The job has no Package Link | See [no Package Link](#job-not-in-tracker) |
| The Working folder is empty. Build the package there first | Build the package in the folder **Package Link** opens |
| The job folder could not be checked (...) | Tick again in a few minutes. If it repeats, contact the IT/ERP Administrator or the Director of Technology |
| Build Notes Complete is not ticked | Tick **Build Notes Complete** when the build notes are done |
| There is nobody to name as the author ... | Set **Package Assigned To** |
| The project has no Project Manager in the tracker | Add the project's PMs to the project in the tracker |

Open issues never block a send. They are listed in the comment as a warning.

**A comment that begins Failed — nothing reached the PM** means the request was made but the front matter or the request could not be built. Tick **Send to PM** again. If it fails again, contact the IT/ERP Administrator or the Director of Technology.

See [Send to PM on Package Prep](/workflows/external-engineering/package-prep.html#how-to-send-to-pm), [on Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html#how-to-send-to-pm), and [on Client Submittal](/workflows/external-engineering/client-submittal.html#send-to-pm-refusals).

---

## Why wasn't an upload filed, or why was it filed oddly?
{: #upload-not-filed}

**Nothing was filed, and there is no comment on the row.**

- **Why:** an upload that cannot be filed stays in the File Request's intake folder in Box, and nobody is told. The usual causes are a Job Number on the form that does not match a job in Epicor, or a project with no project folder in Box. Files posted in Teams, or dropped straight into the job folder, are never filed.
- **What to do:** check the File Request's intake folder for the Vendor's file. Check the Project ID and Job Number they entered. Move the file into a new Return round by hand, named as on [Box Folders and File Names](/workflows/external-engineering/box-folders.html#round-names), and enter the return date on the station row. Or ask the Vendor to upload again with the right numbers. If it keeps happening, contact the IT/ERP Administrator or the Director of Technology.

**It was filed, but the comment flags it:**

| The comment says | Why | What to do |
|---|---|---|
| No Send to Vendor folder was found for this job, so it was filed as R0 round 0 | The job had no Sent round named the current way | Check that the return belongs to this job. On an older job with only legacy-named folders this is expected |
| The vendor uploaded a file type the intake does not recognise | The file is filed as `Files_<n>` | Check that it belongs with this job |
| Model files arrived from the vendor with no PDF | The day's batch had no PDF | Ask the Vendor for the PDF |
| Front matter could not be added automatically | The single PDF is filed as the Vendor sent it, without front matter | Run front matter on the PDF before you mark it up. Send to PM still adds front matter to the set it sends |

**It was filed under a round you did not expect.** An upload is always filed under the newest Sent round. If you rejected a return, and so opened the next round, before the Vendor uploaded a missed file for the earlier round, that file is filed under the new round. The new round then counts as returned. Contact the IT/ERP Administrator or the Director of Technology before you tick **Send to Vendor** on that round.

See [What happens when the Vendor uploads](/workflows/external-engineering/initial-vendor-draw.html#vendor-uploads) and [How Vendor uploads are named](/workflows/external-engineering/box-folders.html#upload-names).

---

## What do I do with several PDFs in a return?
{: #several-pdfs}

**What you see:** the upload comment lists several PDFs and says only one can go to the PM. **Send to PM** is refused with "There are *N* PDFs in the latest return".

**Why:** Vendors often send one PDF per fixture. The PDFs are kept and not joined, and front matter is not added to any of them. Send to PM sends exactly one PDF, from the newest upload day of the newest round.

**What to do:** one of these, then tick **Send to PM** again.

- Ask the Vendor for one combined PDF. Their new upload is a new upload day, and Send to PM uses that day.
- Combine them yourself. Put the combined PDF in that upload day's Return folder. Then move the original PDFs into a subfolder of it, or add `_superseded_` to their names.

Send to PM counts only PDFs directly in the newest upload day's folder, ignores names containing `_superseded_`, and counts identical copies once.

---

## Why didn't the PM's card arrive, or the answer show on the row?
{: #pm-card}

| What you see | Why | What to do |
|---|---|---|
| A comment says **Waiting for the PM**, but the PM has no card | On Initial Vendor Draw and Client Submittal, the front matter is built first, then the card goes out in Teams. Cards go to approvers one at a time: the Project Advisor, then the project's PM | Wait a few minutes. Ask the PM to check Teams Approvals. A comment that begins **Failed** means nothing reached the PM: tick **Send to PM** again |
| The PM answered an older card, and nothing changed | A newer **Send to PM** replaced that card. On Package Prep, a comment says the answer to an earlier package approval was ignored | Ask the PM to answer the newest card |
| A date typed into **PM Submittal Last Sent** raised no card | A typed date records a send. It never raises a card, and on Package Prep it does not set PA Approved | Tick **Send to PM** instead |
| A typed **PM Review Result** has no effect on the status | A result counts only if it was entered after the send date | Enter the send date first, then the result |
| The answer is *Revisions Requested*, but the PM approved | The Project Advisor rejected first. A rejection at any step ends the chain | Read the comments on the row, then send revisions to the Vendor |

Reminders go to the current approver on working days. For how the card works, see [Approvals Process](/tools/approvals-process.html) and [What happens when the PM answers](/workflows/external-engineering/initial-vendor-draw.html#pm-answer).

---

## Why does a status look wrong?
{: #status-wrong}

**What you see:** a station's status does not match what happened, or it changes back after you set it.

**Why:** each status is worked out from the row's dates, boxes, and results. A status changed by hand against those rules is changed back. Only a few statuses are set by hand: **Scoping and issue identification** and **PM prep hold** on Package Prep, and **File Working** on Post Processing.

**What to do:**

1. Set the inputs, not the status: tick the box, enter the date, or choose the result.
2. Wait a minute. The tracker's automations can take up to a minute, and some run one after another.
3. Check the order of dates. A PM result counts only when it was entered after the send date.
4. A job that shows **Held for issue** is held by an open issue with **Hold Job** ticked. Resolve the issue, or untick **Hold Job**. Do not change the status.
5. Dates and results the flows stamp are overwritten on the next run. Use the tick, not a typed date.

See [Package Prep](/workflows/external-engineering/package-prep.html) and the status table on [Client Submittal](/workflows/external-engineering/client-submittal.html).

---

## Why didn't an issue post appear?
{: #issue-not-posted}

**What you see:** you set an issue's **Question Status** to *question asked*, and nothing posted in the project Team's **EXT Engineering** channel. **Issue Post Link** is empty.

| Why | What to do |
|---|---|
| The status went from blank to *question asked*. Only a change from *not sent* to *question asked* posts | Set **Question Status** to *not sent*, then to *question asked* |
| The issue is not linked to a station row | Link the station row it concerns, then set *not sent* and *question asked* again |
| The issue already has a post. A second *question asked* does not open another thread | Follow up in the existing thread from **Issue Post Link** |
| The project Team has no **EXT Engineering** channel. **AUTO PM Thread** on Job Summary may read "No EXT Engineering channel found" | Ask for the channel to be added to the project Team, then clear **AUTO PM Thread** to try again |

The resolved reply works the same way: it posts only when the status changes from *question asked* to *resolved*.

See [How do I raise an issue for the PM?](/workflows/external-engineering/package-prep.html#how-to-raise-an-issue)

---

## Why is a released job still waiting at Post Processing?
{: #post-processing-waiting}

**What you see:** the Client Submittal shows *Released to post processing*, but the Post Processing row is not at **Ready for Post-Submittal**.

That is expected. Client Submittal releases on the approved drawing alone. Post Processing then waits for the Vendor's 3D model and the field-dimension adjustment. Read the row's status:

| Status | What it is waiting for | What to do |
|---|---|---|
| Waiting for 3D | The Vendor's 3D model | It arrives through the File Request and **3D Received** ticks itself. Tick **3D Not Needed** if the job needs none |
| Review 3D | You | Review the model, then tick **3D Reviewed** |
| Waiting for field dimensions | You | Collect them and tick **Field Dimensions Collected**, or tick **FDs Not Needed** |
| Send field dimensions | You | Tick **Send to Vendor** on the Post Processing row. With no round open, the first tick only opens the folder: add the field dimensions to it, then tick again to share it |
| Waiting on vendor (field dimensions) | The Vendor | The adjusted model comes back through the same File Request |
| Review FD adjustment | You | Review it, then tick **FD Adjustment Reviewed** |

See [Post Processing](/workflows/external-engineering/post-processing.html#vendor-work-wait) for the full sequence.

## Why didn't 3D Received tick?
{: #three-d-received-missing}

**What you see:** the Vendor says they returned the 3D model, but **3D Received** on the Post Processing row is still unticked.

The tracker looks at each return's files, and inside its zips, for a 3D model. A zip it cannot read (damaged, nested, or a 7z or rar file) is not read, so nothing ticks. Open the files yourself. If the 3D model is there, tick **3D Received**. A later return with only 2D files never clears it.

## Why does the schedule show a Vendor Work Hold?
{: #vendor-work-hold}

**What you see:** an External Engineering job's post-submittal shows **Vendor Work Hold** in the engineering schedule, and is not scheduled before about ten business days out.

Epicor shows Approved as soon as the client approves the 2D drawings. The Vendor's 3D model and the field-dimension adjustment are still tracked on the Post Processing row, so the schedule does not treat the post-submittal as ready until that row reaches **Ready for Post-Submittal**. The hold is counted as waiting on the Vendor. It lifts at that point. A job with no tracker row is not held.

## Why wasn't PA Approved set in Epicor?
{: #pa-approved}

**What you see:** the package was sent to the PM, but PA Approved is not ticked on the job in Epicor.

| What the row shows | Why | What to do |
|---|---|---|
| A comment: "PA Approved was not set in Epicor", with a reason | Epicor did not take the write, or the job was found on both sites or neither | Tick PA Approved on the job in Epicor by hand. If you cannot, ask the Epicor contact under [Getting Help](#getting-help) |
| No PA Approved comment, and **PM Submittal Last Sent** was typed by hand | A typed date sets nothing in Epicor | Tick **Send to PM** next time, or tick PA Approved in Epicor by hand |
| No PA Approved comment, and the send was ticked | The job was already approved in Epicor, so nothing was changed | Nothing |

The send to the PM goes ahead either way. PA Approved is one of the milestones the [FE to PE release](/workflows/fe-to-pe-release.html) check looks for, so set it before the job reaches Post Processing. See [How do I send the package to the PM?](/workflows/external-engineering/package-prep.html#how-to-send-to-pm)

---

## Why didn't a Sent round open after a client return?
{: #no-round-after-client-return}

**What you see:** the client returned the job, and there is no new round in `02_Sent`, or **Send to Vendor** says "The client has already returned this job and no Sent round is open".

| How the client returned it | Why no round opened | What to do |
|---|---|---|
| *approval received - needs triage* | Nothing opens until you say how the client returned it | [Classify the approval](/workflows/external-engineering/client-submittal.html#triage) |
| *approved* | A plain approval opens no round until you tick **Send to Vendor** | [Release to Post Processing](/workflows/external-engineering/client-submittal.html#release). The 3D model and field dimensions are handled there |
| *revise and resubmit* | A round opens only when the row reads *revise and resubmit* and **Back from client**. A return recorded before 30 November 2026 did not open one | Check both fields. If the round is still missing, make it by hand in `02_Sent` with the next name (see [Round names](/workflows/external-engineering/box-folders.html#round-names)), copy in the Vendor's latest return and the client's markup, then tick **Send to Vendor** |
| Any, with a comment that a Sent round is already open | A round is still waiting on the Vendor, so no new round was opened | Mark up that open round and tick **Send to Vendor** |
| Any, with a comment "There is no returned folder to copy into the next round yet" | The Vendor has never returned anything for this job, so there is nothing to copy | Contact the IT/ERP Administrator or the Director of Technology |

**The round opened, but without the client's markup.** The comment says "No client PDF was found in the job's 02_Returned folder" or "The client's PDF was found but could not be copied". Add the client's markup to the round by hand, then tick **Send to Vendor**. The PM files markups in `02_Returned` of the job's scope folder. See [The client scope folder](/workflows/external-engineering/box-folders.html#scope-folder).

See [How a client return branches](/workflows/external-engineering/client-submittal.html#how-a-client-return-branches).

---

## Getting Help

- **The tracker, the flows, Box filing, and Teams posts:** Director of Technology or IT/ERP Administrator
- **Epicor (external drafting mark, PA Approved, job status):** IT/ERP Administrator
- **A PM's answer or an issue:** the job's PM, in the job's thread in the **EXT Engineering** channel
- **Process questions:** your Managing FE

## See Also

- [Box Folders and File Names](/workflows/external-engineering/box-folders.html) - Folder tree, round names, and upload names
- [Notifications and Where to Look](/workflows/external-engineering/notifications.html) - Where each event shows up
- [Common Mistakes](/reference/common-mistakes.html) - Everyday gotchas
