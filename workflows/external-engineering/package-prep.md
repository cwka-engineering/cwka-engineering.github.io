---
layout: default
title: Package Prep
permalink: /workflows/external-engineering/package-prep.html
parent: External Engineering
grand_parent: Workflows
nav_order: 2
corpus_tags: [general]
---

# Package Prep

> **Related**: [External Engineering](/workflows/external-engineering/) | [Station Owners and Who Does What](/workflows/external-engineering/station-owners.html) | [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Material Specs for Vendors](/workflows/external-engineering/material-specs.html) | [Box Folders and File Names](/workflows/external-engineering/box-folders.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-11-28.*

Package Prep is the first station. The Package Prep owner scopes the job, gets the PM's answers to open questions, builds the package the Vendor will work from, and sends it to the PM for review. The station is done when the PM approves the package. The job then moves to [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html).

Work from the job's **Package Prep** row in the External Engineering Tracker. Your **My To-Do** interface lists the jobs that are yours to act on.

| Who | Does what at this station |
|---|---|
| **Package Prep owner** | Scopes the job, raises issues, builds the package and the material schedule, sends the package to the PM |
| **Project Manager (PM)** | Answers issues in Teams, reviews the package and approves it or asks for revisions |
| **Client Submittal owner** | Takes over the follow-up work on the job (issues for the PM, material questions, spec changes) once it has left Package Prep |

There is generally no Lead Engineer on an External Engineering job. The lead work falls to the Package Prep owner or the Client Submittal owner, by capacity.

**Set the inputs, not the status.** Each station's status follows from its dates, boxes, and results within about a minute. A status changed by hand against those rules is changed back. Tick the box or enter the date, then wait for the status to catch up.

---

## How a job arrives
{: #how-a-job-arrives}

You do not create the job. It arrives on its own.

1. **Epicor assigns the parent job to EXT1, EXT2, or EXT3.** The Epicor feed checks every hour on weekdays and adds the job within the hour. A closed job is not added. A manufacturing job (`####.M.` or `####.W.`) is not added. An engineering dot release is.
2. **The tracker creates the rows.** The job gets one row in **Job Summary** and one row in each of the four station tables: Package Prep, Initial Vendor Draw, Client Submittal, and Post Processing.
3. **The job's Box folder is created.** The folder is `04_EXT_Packages\<job>_EXT` under the project's `02_WORKING_Drawings_Models`. **Package Link** on the Package Prep row opens the package folder, `01_Initial`. An older job may use `01_Working` instead. That folder is the same package. See [Box Folders and File Names](/workflows/external-engineering/box-folders.html).
4. **The job's thread opens in EXT Engineering.** The project Team's **EXT Engineering** channel gets a thread for the job. That thread is where the PM sees the package and submittal sent and answered, the client's return, issues, and the handoff to core FE.

New jobs from the feed have no people set. Date changes, a client status change, and similar Epicor events appear as record comments on the Job Summary row.

**Never clear and retype a job number.** Doing that creates a second set of station rows. A job typed in by hand still gets its station rows.

If a job does not appear, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).

---

## How do I scope the job?
{: #how-to-scope}

1. **Package Prep owner:** set the Package Prep status to **Scoping and issue identification**. This status is set by hand.
2. **Package Prep owner:** check the Vendor and the project's PMs. Link the Vendor on the Job Summary row.
   - On the next feed run, one linked Vendor with an EXT code is written to Epicor as the job's team code.
   - Linking **Cancelled** clears the team in Epicor and completes the job.
   - A Vendor with no EXT code, or two Vendors, is left unchanged in Epicor. **AUTO Sync Note** on Job Summary says why.
3. **Package Prep owner:** set **Package Assigned To**. Add notes in **Package Notes** as needed. Package Notes are quoted on the PM's package card.
4. **Package Prep owner:** raise an issue for anything the PM has to answer before the package can be built. See the next section.
5. **Package Prep owner:** tick **Scoping Complete** when the job is ready for a package.
   - The status becomes **Package prep**.

---

## How do I raise an issue for the PM?
{: #how-to-raise-an-issue}

An issue is a question for the PM about the job's scope or drawings. Scoping is the usual time to raise one. The same steps work later from Initial Vendor Draw, Client Submittal, or Post Processing. A Vendor's question is not an issue. See [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html#vendor-questions).

1. **Package Prep owner:** create a row in the **Issues** table. Fill in:

   | Field | Enter |
   |---|---|
   | **Question** | The question, written for the PM |
   | Station row | The Package Prep row it concerns. One issue can cover several jobs |
   | **Question Type** | The kind of question |
   | **Raised At Station**, **Question Asked By**, **Issue Assigned To** | The people involved |
   | **Question Status** | Leave it at *not sent*. Nothing is posted yet |

2. **Package Prep owner:** tick **Hold Job** when the job cannot move on until the PM answers.
   - The station shows **Held for issue**, and Job Summary lists the issue under Open Holds.
3. **Package Prep owner:** set **Question Status** to *question asked*.
   - The issue posts once in the project Team's **EXT Engineering** channel: the issue number, the question, who asked, who it is assigned to, the job, the type, and whether the job is held. Those people are mentioned.
   - The job's thread in EXT Engineering gets a pointer to the issue.
   - **Issue Post Link** on the issue opens the post. A blank **Date Question Asked** is stamped.
   - A blank status does not post. Set *not sent* first, then *question asked*.
4. **PM:** answers in that Teams thread.
5. **Package Prep owner:** type the PM's answer into **Answer**. PMs have comment access only, so the team enters it. The thread is not copied onto the record.
6. **Package Prep owner:** set **Question Status** to *resolved* when the answer settles it.
   - The hold clears, and the station status follows.
   - A blank **Date Resolved** is stamped.
   - The issue post gets a reply with who closed it, the date, and the answer.
   - If the answer does not settle it, leave the issue at *question asked* and follow up in the thread.

Hold a job with an issue, not by changing the status.

---

## How do I prepare the material schedule and tags?
{: #how-to-material-schedule}

**Material specs must be complete at package handoff.** On an internal job the PM gathers material specs as they can. Vendors have no Epicor or toolkit access, so they work only from the material schedule in the package. That work defaults to the Package Prep owner.

Finish the material schedule and the tags before you send the package to the PM. The package the PM approves is the package the Vendor receives.

What a complete material schedule contains, the tags, and who owns each part are on [Material Specs for Vendors](/workflows/external-engineering/material-specs.html).

---

## How do I build the package?
{: #how-to-build-package}

1. **Package Prep owner:** build the package in the folder **Package Link** opens (`01_Initial`, or `01_Working` on an older job). Include the material schedule.
2. **Package Prep owner:** tick **Package Created** when the package is built.
3. **Package Prep owner:** assign the person who writes the build notes on the row.
   - The status shows **Build notes working**.
4. **Build notes writer:** writes the build notes. Add comments in **Build Note Comments**. They are quoted on the PM's package card.
5. **Package Prep owner:** tick **Build Notes Complete** when the build notes are done.

---

## How do I send the package to the PM?
{: #how-to-send-to-pm}

The PM reviews the package before anything goes to the Vendor.

1. **Package Prep owner:** tick **Send to PM** on the Package Prep row. The box unticks itself.
2. **The tracker checks the row.** It needs a **Package Link** that opens, a package folder with files in it, **Build Notes Complete** ticked, someone named on the row to send it, and at least one PM on the project in the tracker.
3. **If the send is sent:**
   - One approval card goes to the project's PMs in Teams. Its title is **Package approval** and the job number. It links the package folder and quotes **Package Notes**, **Build Note Comments**, and any open issues.
   - **PM Submittal Last Sent** is stamped, the status becomes **Submitted to PM**, and the PM's review result is set to *Pending*.
   - **PA Approved is set in Epicor** on the job. On an External Engineering job the Package Prep owner stands in for that approval. It is one of the milestones the [FE to PE release](/workflows/fe-to-pe-release.html) check looks for. A job already approved is left alone. A comment on the row says it was set. If Epicor does not take it, the comment says so: tick PA Approved on the job in Epicor by hand. The send still goes ahead.
   - The job's thread in EXT Engineering gets a "package sent" post, and the Job Summary row gets a matching comment.
4. **If the send is blocked:** a record comment on the Package Prep row says nothing was sent and lists what is missing. The comment mentions the person in **Package Assigned To**. Fix what it lists and tick **Send to PM** again.

The package card has no PDF and no front matter. Open issues are listed on the card. They do not block the send.

A date typed by hand into **PM Submittal Last Sent** records a send but raises no card and does not set PA Approved. Use the tick. On that manual path, type the date first and the result second: a result counts only if it was entered after the send date.

---

## What happens when the PM answers?
{: #pm-answer}

The first PM to answer decides. The answer is written to **PM Review Result** on the Package Prep row, with a comment. The job's thread in EXT Engineering gets the answer and the PM's comments.

**The PM approves.**

1. **PM Review Result** becomes *Approved*.
2. The status becomes **Package complete**. The job's Initial Vendor Draw row becomes **Queue to handoff to vendor**.
3. **Package Prep owner:** hand the package to the Initial Vendor Draw owner. The comment on the row says to. The handoff itself is not a card.

The next station is [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html).

**The PM requests revisions.**

1. **PM Review Result** becomes *Revisions Requested*. The PM's comments on the card are the instruction.
2. The status becomes **PM revisions requested**.
3. **Package Prep owner:** fix the package in the same folder, then tick **Send to PM** again. The new tick is a new send and a new card. An answer to the earlier card is ignored.

If the card does not arrive or the answer does not show on the row, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html).
