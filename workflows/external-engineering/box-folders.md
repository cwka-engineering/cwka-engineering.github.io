---
layout: default
title: Box Folders and File Names
permalink: /workflows/external-engineering/box-folders.html
parent: External Engineering
grand_parent: Workflows
nav_order: 6
corpus_tags: [general]
---

# Box Folders and File Names

> **Related**: [External Engineering](/workflows/external-engineering/) | [Package Prep](/workflows/external-engineering/package-prep.html) | [Initial Vendor Draw](/workflows/external-engineering/initial-vendor-draw.html) | [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html) | [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) | [Troubleshooting](/workflows/external-engineering/troubleshooting.html)

*Current as of 2026-12-22.*

Every External Engineering job has one job folder in Box, under the project's `03 Engineering\02_WORKING_Drawings_Models\04_EXT_Packages`. The tracker's flows make the folder, copy the package into a new Sent round for each send, and file each Vendor upload into a Return round. The flows find every folder by its name, so keep the names as they are.

You do not need the names to do the work. The comments on the station rows link the folder each step made. Use this page to find a round, to read a name, or to fix a folder by hand.

---

## The job folder
{: #job-folder}

```
<project folder>\03 Engineering\
  02_WORKING_Drawings_Models\
    01_FE_Models\                 the conformant Rhino model, made in Post Processing
    04_EXT_Packages\
      <job>_EXT\                  one per job, for example 1200.001_EXT
        01_Initial\               the package
        02_Sent\                  one folder per Sent round
        03_Return\                one folder per Vendor upload day
  03_OUTGOING_Submittals\
    <job> - <description>\        the job's client scope folder
      00_Internal_Review\
      01_Outgoing\
      02_Returned\
```

| Folder | What it holds | Who writes to it |
|---|---|---|
| `<job>_EXT` | The job's External Engineering files. The name has no description, to keep paths short | Made by the tracker when the job arrives. Do not rename it |
| `01_Initial` | The package the Vendor works from, with the material schedule. **Package Link** on the Package Prep row opens it | The Package Prep owner builds it. Once the job has left Package Prep, the Client Submittal owner can change it |
| `02_Sent` | One round folder per Sent round. Each is what the Vendor was sent, or is about to be sent | The flows make each round. The station owner marks up the files in an open round before **Send to Vendor** |
| `03_Return` | One round folder per upload day. Each is what the Vendor returned that day | The flows file every upload here. Do not add files, except to [combine several PDFs](/workflows/external-engineering/initial-vendor-draw.html#vendor-uploads) |
| `01_FE_Models` | The Rhino model translated from the Vendor's files | The Post Processing owner. See [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) |

Under `03 Engineering` there is also a folder named `04_EXTERNAL_Project Handoff`. It is not the job folder, and the flows do not use it.

### Older folder names
{: #older-names}

New jobs get the names above. Older jobs keep the names they were made with, and the flows accept both, because they find each folder by how its name starts.

| New name | Older names still accepted |
|---|---|
| `<job>_EXT` | `<job>_EXT_<description>` |
| `01_Initial` | `01_Working`, `01_Working Package` |
| `02_Sent` | `02_Sent to Vendor` |
| `03_Return` | `03_Returned`, `03_Return from Vendor` |

An older `01_Working` is the same package as `01_Initial`. When a job has no Return folder yet, the first upload makes one named `03_Return`.

---

## The client scope folder
{: #scope-folder}

The job's submittal folder is under `03 Engineering\03_OUTGOING_Submittals`, named `<job> - <description>`. It is the same scope folder any internal job uses. The flows find it by the job number at the start of the name.

| Folder | What it holds | Who writes to it |
|---|---|---|
| `00_Internal_Review` | The set sent to the PM for review: the Vendor's PDF with the cover, title sheet, and schedules in front. Earlier review files move to its `ARCHIVE` folder | **Send to PM** on Initial Vendor Draw or Client Submittal |
| `01_Outgoing` | The approved set that goes to the client | Copied there when the PM approves |
| `02_Returned` | The client's returned markups | The PM files them, as on any job |

The review file is named as on any submittal, `[EpicorCode]_R<n>_YYYYMMDD.pdf`, with the client revision and the date. See [File Naming Conventions](/reference/reference-tables/file-naming-conventions.html).

When a round opens from an *approved as noted* or a *revise and resubmit* return, the newest PDF in `02_Returned` is copied into the new Sent round. The PM files the client's markup there, as on any job. If it is not there yet when the round opens, the comment on the row says so: add the markup to the round by hand.

---

## Sent and Return round names
{: #round-names}

Sent rounds are named one of two ways:

```
<job>_R<n>_<yyyyMMdd>_r<k>      for example 1200.001_R1_20261103_r2
<job>_AAN_<yyyyMMdd>_r<k>       for example 1200.001_AAN_20261120_r3
```

| Part | Meaning |
|---|---|
| `R<n>` | The client revision the Vendor's work will become. **R0** is before the client has seen anything. **R1** is after the original submittal comes back. **R(n+1)** is after revision n comes back. It is read from the Client Submittal row's revision when the round opens |
| `AAN` | An *approved as noted* round: the client approved with notes that go back to the Vendor. It carries no R |
| `<yyyyMMdd>` | In `02_Sent`, the day the round opened (for the first round, the day of the first send). In `03_Return`, the day the upload arrived |
| `r<k>` | The Vendor round: one more than every Sent round already in the folder, R and AAN together. It starts at `r0` and never restarts, not even at a new R |

A Return round has the same name pattern, with the R or AAN and the `r` of the Sent round it answers and the day it arrived: `<job>_R<n>_<received>_r<k>` or `<job>_AAN_<received>_r<k>`. Several upload days for one round make several Return folders with the same R and `r`.

Case does not matter to the flows. A folder named any other way is not matched to a round.

### What opens a Sent round
{: #what-opens-a-round}

| What happens | What the new round holds | Name |
|---|---|---|
| The first **Send to Vendor** on the job | A copy of `01_Initial` | `<job>_R0_<date>_r0` |
| The station owner rejects a Vendor return card | A copy of that return | `R<n>`, next `r` |
| The Project Advisor or the PM rejects the drawings, with no round already open | A copy of the Vendor's return | `R<n>`, next `r` |
| The first **Send to Vendor** tick on the Post Processing row, with no round open (field dimensions) | A copy of the Vendor's latest return. Nothing goes to the Vendor yet | `R<n>`, next `r` |
| **Last Returned By Client As** is set to *approved as noted* | A copy of the Vendor's latest return, and the client's newest PDF from `02_Returned` | `AAN`, next `r` |
| The Client Submittal row reads *revise and resubmit* and **Back from client** | A copy of the Vendor's latest return, and the client's newest PDF from `02_Returned` | `R<n>`, next `r` |

`R<n>` is the client round number the tracker row reports, and the next `r` is one higher than the highest `r` already in `02_Sent`. Only the first send shares the round with the Vendor as it opens. Every other round opens unshared: mark it up, then tick **Send to Vendor**, which shares it. A *revise and resubmit* return opens nothing while a Sent round is still waiting on the Vendor. For a field-dimension send with no round open, the first **Send to Vendor** tick opens the round and the second shares it. The job's Latest Round and Round State on the tracker say which one the next tick will do (see [Client Submittal and Revisions](/workflows/external-engineering/client-submittal.html#job-round)).

**Ticking Send to Vendor again before the Vendor returns anything** shares the same round again. Nothing new is copied from `01_Initial`. A file already in the round with the same content is skipped. A changed file with the same name is copied in with the time in front of its name (`<HHmmss>_<name>`).

### A worked example
{: #worked-example}

Job `1200.001` through its life. Dates are examples.

| Step | Folder made | Notes |
|---|---|---|
| First **Send to Vendor** | `02_Sent\1200.001_R0_20261014_r0` | A copy of `01_Initial`, shared with the Vendor |
| The Vendor uploads | `03_Return\1200.001_R0_20261016_r0` | Answers round r0 |
| The Initial Vendor Draw owner rejects the return card | `02_Sent\1200.001_R0_20261017_r1` | A copy of that return. Marked up, then shared by **Send to Vendor** |
| The Vendor uploads | `03_Return\1200.001_R0_20261021_r1` | |
| The owner approves the card, ticks **Send to PM**, and the PM approves | `00_Internal_Review\1200.001_R0_20261022.pdf`, then a copy in `01_Outgoing` | No new Sent round. The client revision becomes *original submittal* |
| The client returns it *revise and resubmit* | `02_Sent\1200.001_R1_20261103_r2` | R1, because the original submittal came back. `r` keeps climbing from r1 to r2. Holds the Vendor's latest return and the client's markup |
| The Vendor uploads the revision | `03_Return\1200.001_R1_20261107_r2` | The owner approves the card, ticks **Send to PM**, and the PM approves. The client revision becomes *revision 1* |
| The client returns it *approved as noted* | `02_Sent\1200.001_AAN_20261120_r3` | No R. Holds the Vendor's latest return and the client's markup |
| The Vendor uploads | `03_Return\1200.001_AAN_20261124_r3` | Reviewed and sent to the PM as before |

### Legacy-named folders
{: #legacy-folders}

Some older jobs have round folders that were named by hand before this convention:

| Where | Names like |
|---|---|
| `02_Sent` (or `02_Sent to Vendor`) | `<job> - <description>_IREV1 <date>`, `<job> - <description>_WP` |
| `03_Return` (or `03_Returned`) | `<job>_REV0_<date>` |

The flows never share these folders and never match a return to them. They do count as rounds that happened, so the next `r` is numbered past them. When a job has no return named the new way, the newest legacy return is the one copied into the next round.

Do not rename a round folder by hand. If a round has to be made by hand, give it the exact name pattern above, with the next `r`.

---

## How Vendor uploads are named
{: #upload-names}

Every file the Vendor uploads is filed in that day's Return round and renamed, except Inventor and Revit files.

| File | Filed as |
|---|---|
| PDF | `Submittal_<n>.pdf`, the next free number in that Return round |
| Archive (`.zip`, `.7z`, `.rar`) and any other file (DWG, STEP, DXF and so on) | `Files_<n>.<ext>`, on one counter, so a zip and a DWG never share a number |
| Inventor and Revit files (`.ipt`, `.iam`, `.ipn`, `.idw`, `.rvt`) | The Vendor's own name, because assemblies and drawings find their parts by file name. An earlier file with the same name is set aside as `<name>_superseded_<HHmmss>` |

- The Vendor's original file name is kept in the Box description of each renamed file.
- A re-upload takes the next number. It is never matched to an earlier file by name.
- Nothing inside an archive is renamed.
- When a day's batch holds exactly one PDF, the cover, title sheet, and schedules are added in front of it as a new Box version of `Submittal_<n>.pdf`.

The job, R, and `r` are in the Return round's name, so the file names do not repeat them.

---

## What the Vendor can see
{: #vendor-access}

The Vendor's Box contacts (from the Vendors table) are invited as viewers on each Sent round that **Send to Vendor** shares, and on nothing else. They cannot see `01_Initial`, `03_Return`, a Sent round that has not been shared yet, the scope folder, or the rest of the project.

Mark up an open round freely before you tick **Send to Vendor**. The Vendor sees it only when it is shared.

---

## How the Vendor returns files: the Box File Request
{: #file-request}

Vendors return files only through the Box File Request linked in each release post in their Teams thread.

1. **Vendor:** uploads through the File Request, entering the **Project ID** and **Job Number** on the form. The post asks for one PDF for the whole job and the working files as one zip.
2. The upload lands in the File Request's intake folder, then is filed into the job's `03_Return` and renamed as above.

Files posted in Teams, or put straight into the job folder, are not filed and do not count as a return. If an upload stays in the intake folder, see [Troubleshooting](/workflows/external-engineering/troubleshooting.html#upload-not-filed).

---

## Path length and zips
{: #path-length}

Box Drive stops syncing a file whose full local path passes the 260-character Windows limit. The project folder name, the job folder, the round folder, and the file name all count. A long project name leaves less room. The short `<job>_EXT`, `Submittal_<n>` and `Files_<n>` names are there to keep paths under the limit.

- **Extract zips outside Box Drive**, on a short local folder such as `C:\EXT\<job>\`. Inventor zips nest several levels deep and can pass the limit when extracted inside Box Drive.
- **Keep the package flat.** When a package has items that will pass the limit once copied into a Sent round, the Send to Vendor comment says how many and how long the longest is. The send still goes. Shorten or flatten the package folders, then tick **Send to Vendor** again.
