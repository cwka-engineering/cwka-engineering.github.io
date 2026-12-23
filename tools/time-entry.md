---
layout: default
title: Time Entry
permalink: /tools/time-entry.html
parent: Tools
nav_order: 3
has_children: true
mermaid: true
---

# Time Entry

> **Related**: [Epicor Usage](/tools/epicor/)

This document covers time entry procedures using both Epicor and Toggl for Engineering staff.

## Deadlines

All time for the week must be fully entered in Epicor by **EOD Friday (6pm EST)**. A department reminder is sent at 6pm EST each Friday.

Every line must show **Submitted**, not only **Entered**. Entered lines never reach approval. After entering or pasting time, check the status column, select any line that is still Entered, and click **Submit**.

- **Best practice**: Enter time at EOD every day — don't let it accumulate.
- **PTO / sick days**: Enter your time before you leave. Do not assume you'll catch up Monday.
- **Engineering Consultants**: Consultants do not use Paylocity, where employees request PTO. Tell the department the dates you cannot work on the [Blackout Date notification form](https://airtable.com/app6Vg6lB7KeTGE7S/pagXwNJfgUEtWENrF/form). Those dates show on the time-off calendar and in the engineering schedule.
- **Weekend work**: Any time worked over the weekend must be entered before the start of work **Monday (9am EST)**.
- **Month end**: When a month ends mid-week, enter that month's time by the **1st** of the next month, without waiting for Friday.

> The previous Monday 12pm EST deadline has been retired. Friday EOD is the new standard.

## Corrections & Retroactive Entries
{: #corrections}

**Prior-week corrections:** Monday is the window to correct the previous week's entries before payroll is processed. After that, the prior week is locked — do not add or alter time entries for a week once payroll has been run.

**No retroactive additions:** Time may not be added to a prior week after payroll has been processed. If you missed an entry, flag it to your manager — do not back-fill it unilaterally.

### Working ahead of job creation
{: #working-ahead-of-job-creation}

Engineers sometimes begin work before the operations team has built out the scope-specific E-jobs in Epicor. In this case:

1. **Clock to the project bucket job** (`####.ENG`) in the interim
2. **Include a detailed labor note** describing the specific scope you were working on — this is critical for reallocation
3. Once the E-job is created, coordinate with operations to reallocate the labor to the correct job

Reallocation can reach back into prior weeks as needed, but **must not alter total labor hours** — it is a reassignment of existing time, not a correction of quantities.

**If the prior month closes before reallocation occurs**, the labor remains on the bucket job and cannot be properly attributed to the scope. This distorts project-level metrics for that job. Operations and engineering both have an interest in minimizing how often this happens — if you know an E-job is missing, flag it early rather than letting entries accumulate on the bucket.

## The Monday time check
{: #monday-time-check}

Every Monday a check reads the previous week's labor in Epicor and sends each engineer and consultant a Teams message with anything to fix. The check runs at 6:00 AM Eastern, and each message goes out at 7:00 AM in your own time zone (Eastern if none is set). A week with nothing to fix gets a short all-clear. Fix anything it flags by **end of day Monday**, the same correction window as [Corrections & Retroactive Entries](#corrections).

The check counts approved PTO and holiday time from Paylocity toward the week. If that lookup fails on a given Monday, the message says so and warns that missing hours may include PTO or a holiday that is not reflected yet.

| Flag | What it means | What to do |
|---|---|---|
| **Miss** | Fewer than 40 hours worked for the week, after approved PTO and holiday time | Log the missing time to a job or an indirect code in Epicor |
| **OT** | More than 40 hours worked in the week | Confirm the hours are right. If they are, confirm the overtime with your manager |
| **D10+** | More than 10 hours logged on one day | Check for an accidental duplicate entry that day |
| **Break!** | A day of 6 hours or more with no Break-Time (008) entry | Add the missing Break-Time entry in CrossTimeReview |
| **Lunch?** | A day of 4 hours or more with no gap of about 30 to 60 minutes between entries | Check your clock-in and clock-out times, and add a Break-Time entry if one is missing. A suggestion, not an error |
| **Notes!** | An indirect entry of 1 hour or more with no labor note | Add a note in CrossTimeReview. See [Labor note requirements](#labor-note-requirements) |
| **EngNotes!** | A direct entry of 1 hour or more on an ENG bucket job (`####.ENG`) with no labor note | Add a note. Bucket-job operations always need one |
| **Miscode** | An entry may be coded wrong. The message says why: a code marked do not use, a Break-Time entry that may include lunch, General Indirect "time entry" over the weekly guideline, or a note that fits a more specific code | Reclassify in CrossTimeReview if the message is right. Most of these are suggestions based on the note text or the duration. The do-not-use codes are firmer |
| **Overlap!** | Two entries overlap in clock time | Open both entries and adjust the times so they do not overlap |
| **Idle** | More than 1 hour of Idle Time in the week | Confirm with your manager, or correct the entry |
| **PTO_WASTED** | PTO taken in a week where you already worked 40 hours | PTO beyond 40 hours does not carry over. Confirm with your manager whether it was intended. See [Weekly Time Approval](/tools/time-entry/weekly-approval.html) |
| **No labor rows** | No entries at all for the period | If you worked, submit your time immediately |

Engineering Consultants are not checked for Miss, OT, Break!, Lunch?, or no labor rows; the other checks apply to them. Anyone marked **Skip Time QC** on the engineering Roles table is not checked at all and gets no message.

## How do I clock into a job using Office MES?
{: #how-to-clock-in-mes}

Office MES → **Start Production** (manufacturing jobs) or **Start Indirect** (bucket jobs) or **Start Rework**. Search for the job, select the operation, and clock in. End the activity and add a labor note when done.

## How do I record rework time?
{: #how-to-record-rework}

Office MES → **Start Rework** (same job pool as production, flagged differently in backend). In Time and Expense Entry, check the Rework box, pick the reason that matches the cause, and add a short description.

For FE work the usual reason is **drawing error**: an engineering mistake that means a part is recut or the model and files are redone. The other causes are tracked separately, such as a client design change after approval, an assembly error, a material quality problem, or a machine or finishing error.

A client change made under a change order is normally not rework. Ask your manager if you are not sure.

## How do I enter time from a spreadsheet?
{: #how-to-paste-time}

If you keep your own log, you can paste it into Time and Expense Entry. Start from the [Excel template for pasted time entry](/onboarding/quick-start.html#epicor-access-and-resources) and save your own copy; do not edit the shared one.

**Set up once, in each company (CWK and DFW):**

1. In Time and Expense Entry, open the three-dot menu and personalize the grid columns so their order matches the spreadsheet. Keep the blank column that lines up with Epicor's checkbox column, or the paste shifts.
2. Click **Save Layout**.
3. In your copy of the spreadsheet, use the tab for that site and set your own resource group (fabrication engineering) and resource ID. Your employee ID is different at each site.

**Fill in each row:**

| Field | What to enter |
|---|---|
| Status | Leave as submitted |
| Labor type | Production or Indirect |
| Job | Required on production rows (E-job or `####.ENG` bucket) |
| Indirect code | Required on indirect rows |
| Operation | Required on production rows |
| Note | Required on indirect and bucket rows. See [Labor note requirements](#labor-note-requirements) |
| Rework | Change to true and give a reason only when it is rework |
| Clock in / out | 24-hour decimal hours, so 2:45 PM is 14.75 |

**Paste:** copy your rows, then in the Time and Expense Entry detail grid choose **Paste New**. Paste New adds rows. **Paste Update** overwrites entries that already match, so use it only to correct rows.

**Paste at the right site.** Direct time goes in the company that owns the job. Indirect time can go in either.

**If an error appears:**

- An error that asks you to continue or abort names a bad row, such as a missing operation, a wrong job, or a production row with an indirect code. The rows before it are already in. Refresh, fix the row, and paste only from that row down.
- A message with only **OK**, such as "Row is modified by another user", usually still imports. Check the rows afterwards.

Then check the daily totals and confirm every line shows **Submitted**.

## Time Codes

### Indirect Entries
Used for time not billable to a specific project.

- **IND General Indirect**
- **001** Sales Engineering, (for assigned engineering work for projects not under contract)
- **003** Training (applies to both trainer and trainee, time spent improving workflow/skills)
- **004** Company Meetings, (for large group meetings that are not project specific)
- **005** Holidays DO NOT USE
- **006** PTO DO NOT USE
- **008** Break Time (15 min breaks only, DO NOT INCLUDE LUNCH)
- **009** ENG Assistant (support duties; mainly PE printing travelers for the production team)
- **012** ENG Dept Improvement (for assigned development of departmental assets)
- **015** Machine Maintenance (fixing computer problems >15 min)
- **017** ENG Administration (for true departmental administrative work — post-mortems, operational oversight, departmental coordination)
- **020** Project Advisor (for the PA while performing review or advisory duties with engineering staff)

## Production Entries (Bucket Jobs)

For direct labor that applies project-wide, not job-specific. See the [Operation Selection Guide](#operation-selection-guide) for full definitions and boundary rules.

**Example Job Name**: `1234.ENG`

- Design Engineering
- Fabrication Engineering
- Lead Coordination
- Project Meetings
- BIM Coordination

**Note**: If your name isn't under resource, change Resource Group in Time and Expense Entry.

## Production Entries (Job Specified)

For direct labor on specific jobs. See the [Operation Selection Guide](#operation-selection-guide) for full definitions and boundary rules.

### FE Example Job Name: `E1234.123`
- Submittal (drawing/modeling prior to client approval)
- Post-Submittal (modeling/drawing after client approval, prior to PE Release)
- Scope Review Meeting / SCOPEMTG (scope-specific internal meetings — PA reviews, PE handoffs, Eng/Prod troubleshooting) *(available on projects kicked off June 1, 2026 or later)*

### PE Example Job Name: `1234.123`
- Prod Engineering (reviewing, programming, reworking jobs)

### GS (Grouped Submittal) Example Job Name: `E1234.GS.123`
- Submittal only — a GS job never carries Post-Submittal or any other operation. See [Grouped Submittal (GS) jobs](#direct-gs-jobs) below.

---

## Operation Selection Guide
{: #operation-selection-guide}

Choosing the correct operation matters — project labor reports and change order back-calculations depend on entries being classified accurately. Use this guide when you are unsure where time belongs.

```mermaid
flowchart LR
  Q1{Project-specific?}
  Q1 -->|No| IND["Indirect — 003 · 004 · 009 · 012 · 015 · 017 · 020 · 001"]
  Q1 -->|Yes| Q2{Specific E-job?}
  Q2 -->|"E####.###"| Q5{Meeting or\nproduction work?}
  Q5 -->|"PA / PE / Prod\nmeeting †"| SCOPE["Scope Review Meeting\n(SCOPEMTG)"]
  Q5 -->|"Production work"| Q3{Client approval?}
  Q3 -->|"No — or R&amp;R"| SUB[Submittal]
  Q3 -->|"Yes — any status"| POST[Post-Submittal]
  Q2 -->|"E####.GS.###"| GSSUB["Submittal only\n(no other op)"]
  Q2 -->|"####.ENG bucket"| Q4{Work type?}
  Q4 --> DE[Design Engineering]
  Q4 --> FEB[Fabrication Engineering]
  Q4 --> PMT[Project Meeting]
  Q4 --> BIM[BIM Coordination]
  Q4 --> LC[Lead Coordination]
```

*† SCOPEMTG is available on projects kicked off June 1, 2026 or later. For earlier projects, use Project Meeting on the ENG bucket.*

### Labor note requirements
{: #labor-note-requirements}

- **Indirect entries**: A labor note is **required** on every entry.
- **Direct entries on the ENG bucket (`####.ENG`)** — every ENG-bucket operation (**Design Engineering**, **Fabrication Engineering**, **Lead Coordination**, **Project Meeting**, and **BIM Coordination**): A labor note is **required**. These operations carry the least job-specific context of any direct work — without a note there's no way to reconstruct what was actually done, which matters most when back-calculating engineering costs on a change order.
- **All other direct entries** (E-job, GS, and PE work): A labor note is **strongly preferred**, not required. A note is always worth adding here too — change-order back-calculation and cost reconciliation depend on it, and a blank note is a lost data point even where it isn't mandatory.
- **Office MES users**: Small **IDLE TIME** entries (≤ 5 minutes) are auto-generated by the system between task switches. These are normal and approved — no action needed.

### Direct operations — FE jobs (`E####.###`)
{: #direct-fe-jobs}

**Submittal**
All FE modeling and drawing work prior to client approval. Covers model building, drawing layouts, and shop drawings from start through issuance of the submittal package. If you receive redlines and are revising before an approval decision is issued, remain on Submittal.

**Post-Submittal**
All FE modeling and drawing work after the client issues an approval — Approved, Approved as Noted, Approved with Comments, or Approved with Corrections. Covers redline incorporation, PE release prep, install drawings, and the final release file. The switchover is triggered by the client's approval response, not by your internal decision to start PE prep.

> "Revise and Resubmit" is not an approval — remain on Submittal. Any approval status (even conditional) triggers the switch to Post-Submittal.

**Scope Review Meeting (SCOPEMTG)**
Scope-specific internal meetings on a particular E-job — time spent in a PA review call, an FE-to-PE handoff meeting, or an Engineering/Production troubleshooting conversation. Clocked to the E-job the meeting concerns (`E####.###`), not the ENG bucket.

The boundary with Project Meeting: use the ENG bucket + Project Meeting for PM- or client-facing meetings; use the E-job + SCOPEMTG for PA-, PE-, or Production-facing meetings.

> **Availability:** SCOPEMTG is only present on projects kicked off on or after June 1, 2026. For earlier projects, log scope-specific internal meetings to Project Meeting on the ENG bucket job.

### Direct operations — Grouped Submittal (GS) jobs (`E####.GS.###`)
{: #direct-gs-jobs}

A Grouped Submittal delivers a large or complicated scope that cannot reasonably be designed piecemeal, typically a single large element (e.g. a facade or ceiling) that has been sharded across multiple production jobs for manufacturing or shipping efficiency. It is not a wrapper for several small scopes: construction details are rarely transposed verbatim from one scope to another, so shared details are not a reason to group. A PM can bundle small submittals into a single Transmittal instead.

**Submittal**
The only operation a GS job carries. All FE modeling and drawing work for the grouped scope is clocked here, following the same Submittal/Post-Submittal boundary as a standard E-job (above).

**Once client approval is issued, post-submittal work does not stay on the GS job.** Split it out to each constituent production job and clock post-submittal work there instead — a GS job never carries Post-Submittal or any other operation.

GS jobs aren't pre-created by the master scheduler. Request one from your PA and PM when a scope is too large or complicated to design piecemeal.

> **Numbering note:** The Epicor job number is `E####.GS.###` (e.g. `E1105.GS.123`). Filenames and the toolkit's submittal-scope field never carry the `E` prefix — the same job appears as `####.GS.###` (e.g. `1105.GS.123`) there — see [group submittal handling in the toolkit](/workflows/fabrication-engineer/toolkit/drafting.html#how-to-handle-group-submittal). The drawing title block still lists the actual constituent job numbers.

### Direct operations — PE jobs (`####.###`)
{: #direct-pe-jobs}

**Prod Engineering**
All PE work on a specific job after FE release: reviewing the handoff file, programming, CNC setup, rework oversight, and post-release job coordination.

### Direct operations — ENG bucket (`####.ENG`)
{: #direct-eng-bucket}

**Design Engineering**
Two categories of work belong here:

1. **Early-phase exploratory work** before a specific E-job exists: design modeling, panelization studies, geometry research, scope intake, and concept development.
2. **System-wide procedural generation scripting** for a project — Grasshopper scripts that drive geometry across the project scope. This applies regardless of whether E-jobs are active and can represent a substantial share of the engineering budget on scripted or parametric projects.

> Once you are building a submittal model on a specific E-job, that model work moves to Submittal on that job. Scripting that spans the whole project scope remains on Design Engineering.

*Labor note: **required** — see [Labor note requirements](#labor-note-requirements).*

**Fabrication Engineering**
FE-scope work on the bucket job that spans multiple jobs or cannot be cleanly assigned to a single E-job: quantity/material takeoff prep spanning multiple jobs, BOMing across multiple scopes, redline review when coordinating across jobs, and shop drawings for subcontractors. If the work applies cleanly to one E-job, clock into that E-job instead. The actual modeling/drafting for a grouped submittal is Submittal on the GS job, not Fabrication Engineering — see [Grouped Submittal (GS) jobs](#direct-gs-jobs).

*Labor note: **required** — see [Labor note requirements](#labor-note-requirements).*

**Lead Coordination**
Senior/lead-level coordination work that is neither a meeting nor direct production output: reviewing another engineer's submittal, scope review with the PM, preparing CAD or coordination files for third parties, laser scan processing, WC/PLAM/veneer part creation in a coordination capacity, and mentoring on standards or procedures.

*Labor note: **required** — see [Labor note requirements](#labor-note-requirements).*

**Project Meeting**
Any meeting with a client, GC, design team, or external partner on a specific project. Internal project team standups and weekly project calls also belong here. Clock into the ENG bucket job for that project (`####.ENG`).

*Labor note: **required** — see [Labor note requirements](#labor-note-requirements).*

**BIM Coordination**
Coordination involving the BIM model or third-party BIM, MEP, or lighting consultants — including file conversions for BIM handoffs and lighting takeoffs performed in a BIM coordination context. Standard BOM work and job creation requests do not belong here.

*Labor note: **required** — see [Labor note requirements](#labor-note-requirements).*

### Indirect operations
{: #indirect-operations}

**General Indirect (IND)**
Overhead time with no better home. Common valid uses:
- Non-project-specific email and correspondence
- Brief daily prep
- **Time entry administration** (for engineers not using Office MES): log as a standalone General Indirect entry with a note of "time entry." Should not exceed **45 minutes per week total.** Do not create multi-hour time entry entries — this is a signal that time is being deferred and entered in bulk, which defeats the purpose of labor notes.

**Company Meetings (004)**
Department-wide or company-wide meetings with no project-specific agenda: all-hands meetings, FE/PE schedule review calls, department Q&As, and 3-week outlook discussions when reviewing the queue as a whole. If a meeting involves a specific project's client, GC, or design team, use Project Meeting instead.

**Training (003)**
Any activity where the primary purpose is skill transfer, for both trainer and trainee: onboarding, software walkthroughs, Rhino/Epicor training, and standards reviews.

**ENG Dept Improvement (012)**
Assigned development of department assets: Engineering Toolkit work, plugin and script development, PE checklists, SOP writing, hardware library updates, and new machine setup and qualification. Work should be manager-sanctioned before logging here — in practice, this work is assigned to a small number of senior engineers and overseen by the Director of Technology & Computational Design, in coordination with the relevant Managing FE/PE. See [Engineering Leadership](/onboarding/engineering-roles.html#engineering-leadership).

**Machine Maintenance (015)**
Computer and software issues that interrupt work, threshold > 15 minutes: software installation for a new workstation, VPN troubleshooting, Rhino/GH plugin installs, and virus protection issues. Routine updates and brief restarts under 15 minutes do not qualify.

**ENG Administration (017)**
True departmental administrative work: post-mortem coordination, managing engineering operations, and departmental oversight duties. Does not include PA review meetings or advisory calls with engineers — those belong to **020 Project Advisor**.

**Project Advisor (020)**
For use by the PA while performing review or advisory duties: PA scope review calls, PA job reviews with the assigned engineer, and advisory participation in handoff or troubleshooting meetings. Reserved for staff acting in the PA role. The engineer on the receiving end of a PA call logs to SCOPEMTG on the E-job (June 1, 2026+ projects) — not to 020.

**Eng Assistant (009)**
Support duties, mainly PE printing travelers for the production team. It also covers Epicor part creation, job creation, job scheduling and part name entry done as support work.

**Sales Engineering (001)**
Engineering work performed for projects not yet under contract. Use when assigned to pre-contract scope development.

### Common misclassifications
{: #common-misclassifications}

| Situation | Incorrect | Correct |
|---|---|---|
| Redline revision after client approval | Submittal | Post-Submittal |
| Parametric/GH scripting spanning the project | Submittal or Fab Engineering | Design Engineering |
| Work on a single specific job | Fab Engineering (bucket) | Submittal or Post-Submittal on that E-job |
| Internal all-hands or department schedule review | Project Meeting | Company Meetings |
| Project-specific daily standup | Company Meetings | Project Meeting |
| GH plugin development or toolkit work | Company Meetings | ENG Dept Improvement |
| BOM work unrelated to BIM coordination | BIM Coordination | Fab Engineering |
| Time entry administration | (unlabeled General Indirect) | General Indirect, note: "time entry", max 45 min/week |
| PA review call (advisee, June 1+ project) | Project Meeting on ENG bucket | SCOPEMTG on the E-job |
| PA review call (advisee, pre-June 1 project) | SCOPEMTG (not available) | Project Meeting on ENG bucket |
| PA review call (advisor/PA side) | Project Meeting or 017 | 020 Project Advisor |
| FE-to-PE handoff meeting (advisee) | Project Meeting on ENG bucket | SCOPEMTG on the E-job |
| Eng/Production troubleshooting call (advisee) | Project Meeting on ENG bucket | SCOPEMTG on the E-job |
| Grouped submittal modeling/drafting | Fabrication Engineering on ENG bucket | Submittal on the GS job |
| Post-submittal work on a grouped-submittal scope | Post-Submittal on the GS job | Post-Submittal on the individual constituent job |

## Toggl Time Entry

For engineers not using Office MES, time entry is done via Toggl and exported to Epicor. See **[Toggl Setup & Upload](/tools/time-entry/toggl.html)** for installation, structure, and the Epicor upload procedure.

## Weekly Time Approval

For the approver's side of this process — reviewing, reconciling, and approving a week's entries across both CW and DigiFab — see **[Weekly Time Approval Walkthrough](/tools/time-entry/weekly-approval.html)**.

