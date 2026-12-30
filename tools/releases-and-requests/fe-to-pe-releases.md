---
layout: default
title: FE to PE Releases
permalink: /tools/releases-and-requests/fe-to-pe-releases.html
parent: Releases & Requests
grand_parent: Tools
nav_order: 3
corpus_tags: [fe-release, pm]
---

# FE to PE Releases

> This page is the form and the channel thread. The checklist, the model prep, and the Epicor boxes you still tick are in [FE to PE Release](/workflows/fe-to-pe-release.html). For a job drawn by a Vendor, see [Post Processing and Handoff to PE](/workflows/external-engineering/post-processing.html) for how it reaches this form.

When a job is ready to leave fabrication engineering, submit the [FE to PE Release form](https://airtable.com/app2X7JU998GzDUWj/pagcyNfJ6zPtbXXbv/form) in the Airtable base **Releases & Requests**. One submission is one job. The job stays on the form until Prod Eng is complete, so a released job can still be submitted. The form checks the model, copies the handoff, and posts the result in this channel.

## What you submit

| Field | What to enter |
|---|---|
| **Job** | One job. To release several jobs, submit once for each |
| **Release type** | Complete, Partial, or Final partial. Leave the number blank unless you need a specific partial number. A blank number is one more than the highest partial already filed for the job |
| **Box link** | A link that opens the PE `.3dm`, or blank. A name that contains `PE` is the model, including a description between `PE` and the date, wherever the link sits. The handoff copy is renamed with the date |
| **Submittal PDF** | A Box link to the drawing, or blank. Blank takes a For Record PDF in `01_Outgoing`, then the newest PDF in `02_Returned`. For a job in a grouped submittal, always paste the link: the form does not look in the group's folder |
| **Notes** | Copied onto the channel post. Handoff-meeting requests and late-start coordination go here |

There is no site field. The release post mentions the project's PM, one site tag, and you, named after "requested by" in the headline. CWK Associates is `@CO`. Digifabshop is `@NY`. A CMG release is posted with `@CMG` and the requester. The PM and the site tag stay off that post.

A linked `.3dm` whose name contains `PE` is the file that is checked and filed. A working `_FE` file, a name without `PE`, a blank link, or a link that will not open sends the release to the newest PE-named `.3dm` in the job's `01_FE_Models` folder. A link that opens the PE file does not have to be moved into that folder first.

When the link is blank or is not a PE file, the form looks here. The project folder is the one under Awarded whose name starts with the project number.

`Awarded` / the project folder / `03 Engineering` / `02_WORKING_Drawings_Models` / `01_FE_Models` / a folder whose name starts with the job number

A dot release such as `1148.032.1` often has no folder of its own. Its PE file can sit in the parent job's folder, and the file name has to start with the full number.

## What comes back

You get two Teams messages. The same filing result is posted in **FE to PE Releases**, replied on the job's log thread in **Engineering Bot - Firehose** (the thread the check opened; a silent record channel that only a few people are members of), and posted in the project's **General** channel.

1. **The check.** The verdict, the job, and one link to the findings workbook with the totals. The workbook is also saved next to the model. A check that finds errors still files the handoff. When there are errors, the message groups them by who can act:
   - **To fix in the model**: up to five actions, root causes first, with the rest in the workbook. When later fixes depend on earlier ones, it says to start at the top.
   - **To fix in Epicor**: your own to-do, such as marking BOM Complete or marking materials Engineering Complete.
   - **Waiting on others**: job milestones someone else sets, such as Field Dimensions Received. These are not model fixes.

   The message also compares with the job's earlier checks, for example "Down from 12 errors on the last check", "Same count as the last check", or "First check of this job." Fix the errors before the next release. **Could not run** means nothing was checked and nothing was filed. Fix the link or the file and submit again.
2. **The filing.** What was copied into `Fabrication_Handoff`. Submitting the same release again, the same partial number or another complete release, replaces that handoff file. The earlier file stays in the folder, with superseded and the time in its name. The reply is one line and mentions only the site tag. The Releases post ends with a BOM line: how many of the job's items to buy are marked Ready to Purchase in Epicor. If Epicor cannot be read, the line says so. The BOM line never holds the release. A shipping-components workbook already in the folder is left alone. When `@release-bot` sets or clears Released, that change is its own line on the job log. A command that leaves Epicor alone adds no line.

The handoff folder is:

`Awarded` / the project folder / `03 Engineering` / `02_WORKING_Drawings_Models` / `03_PE_Releases` / the job folder / `Fabrication_Handoff`

The form copies the PE model, renamed with the date and a partial number when you asked for a partial. It copies the submittal PDF you linked, or, when that link is blank, a PDF in `01_Outgoing` whose name ends in `for record.pdf`, or the newest PDF in `02_Returned`. A link that will not open, or a file that is not a PDF, is set aside and that lookup runs. It writes the shipping-components workbook from UD40 for a standard job. A manufacturing job does not get that workbook. A CMG list stays in UD37, so a CMG job gets no workbook from the form.

A veneer takeoff, a cut sheet, or any other extra document is still copied into `Fabrication_Handoff` by you. The form does not go and find it.

The project's General channel gets the same filing result without the PM and site mentions. A CMG project skips that General post. The Releases channel still gets it.

**What the check counts as an error.** The check the form runs is the release gate. Besides the model checks, these job milestones are errors when they are not set: BOM Complete and Field Dimensions Received. So is a material that is not marked Engineering Complete. PA Approval and Client Approval are shown for information only, though client approval still holds Released through the approval gate below. The checker also has a draft stage, which shows some of these as warnings or notes while a job is still in progress. The form's check never does, so an earlier clean run does not guarantee a clean check here. A partial or final partial release is not faulted because the job is already Released. A complete release of an already-Released job that has errors still is.

## When Epicor is set Released

The form does not ask. The flow sets Released itself, and only when every one of these is true:

1. The check ran and found no errors, and the check's Epicor rules ran.
2. The job is already approved: its drawing-package status is Approved or N/A. N/A means client approval does not apply, and it does not hold the release. Internal Review still does.
3. The job is a standard job. A manufacturing job is left as it is.
4. The project name does not contain the word CMG.
5. The job's company is CWK Associates or Digifabshop. The write goes to that company. Any other company is left unchanged.
6. The release record exists, and its release type can be read.

In practice, any QC error holds Released, including a job milestone that is not set yet: BOM Complete, Field Dimensions Received, or a material not marked Engineering Complete. Set the milestones, or use `@release-bot` to set Released. When QC errors held Released, the Releases post ends with a Next line that names you: fix the model, then reply under that post with `@release-bot RELEASE FULL` (or `@release-bot RELEASE PARTIAL n` for a partial).

Any other case leaves the job as it is, and the post names the reason. The flow never clears Released. The files can still be in the handoff. `@release-bot`, below, can set or clear Released without these gates. That change is a line on the job's log thread.

**Release changes in the thread.** When a job's Released flag turns on, off, or on again, a reply under the job's post in FE to PE Releases says what changed and who changed it, from Epicor's change log. That includes a change made by hand in Epicor, and a first release made in Epicor outside the form and the bot. A change the form or the bot made is not posted twice. A job with no thread yet gets no reply. A release to production also replies on the job's thread in **Production Bot - Firehose**, a silent record channel that only a few people are members of.

## Later partials

The first release of a job is the form. That opens the thread. You do not open the form again for the next partial.

1. Add this partial's files to the same `Fabrication_Handoff`. Put `_PARTIAL-NN` in the file name, using the partial's number (`_PARTIAL-02` for partial 2). Leave the earlier files in place.
2. Reply under that job's release post: `@release-bot RELEASE PARTIAL 2`, plus a short note of what this partial contains. In that same reply, @ the project PM and `@NY` or `@CO`. The bot's answer does not ping them. A CMG partial mentions `@CMG`.
3. Use `RELEASE PARTIAL` for every partial, including the last one. The number is the one you type, from 1 to 99. The job comes from the post.

The command is verb first: `RELEASE FULL`, `RELEASE PARTIAL n`. The older order, `FULL RELEASE` and `PARTIAL RELEASE n`, is not accepted and gets the command list back.

`RELEASE FULL` records a complete release. The form does not write the record the bot counts, so `RELEASE FULL` on a thread that only has a form filing is stored as a complete release.

`@release-bot STATUS` shows the job, whether it is Released, who set the flag as it stands (from Epicor's change log), and where it was set: the release form, the release bot, or by hand in Epicor. `@release-bot UNRELEASE` clears Released and leaves the date Epicor stamped. `@release-bot HELP` lists the commands.

Recording a partial runs only when your Teams display name matches a name on the People list. `STATUS` and `HELP` answer for anyone who can post in the thread. If the reply says the command is still working, wait and send `STATUS`. Sending `RELEASE PARTIAL` again records another row.

A reply that does not mention `@release-bot` is conversation. It leaves the folder and Epicor as they are. The bot does not check a model and does not copy files. Use the form again when a new PE model needs the check, or when you want the form to copy the files.

## For project managers

You do not submit this form. Read the reply in **FE to PE Releases**. You are @mentioned there, with the site tag and the engineer who requested the release, on the form's post. General carries the same result without those mentions. A CMG release mentions `@CMG` and does not get the General post. A later submission of the same release is one line, and it mentions only the site tag.

| Line | Meaning |
|---|---|
| Complete release, Partial release, or Final partial release | What FE asked to hand off |
| The folder link | `Fabrication_Handoff` for that job |
| A file marked already there | A previous release left that file in place |
| Partial release n was updated | The same release was filed again. The earlier file is kept, with superseded in its name. The mention is the site tag |
| QC check: passed | The model had no errors |
| QC check: passed with warnings | The model had no errors. The check left warnings to look at in the workbook |
| QC check: issues found | The model had errors. The files were still handed off |
| Released in Epicor | The job was set Released |
| Epicor: … | The job was not set Released. The rest of the line is the reason |
| BOM: all n items to buy are marked Ready to Purchase | Every BOM line bought for the job is marked in Epicor |
| BOM: n of N items to buy are NOT marked Ready to Purchase | Those lines are not marked in Epicor yet. The release was not held up |
| BOM: could not be read from Epicor | Ready to Purchase was not checked. The release was not held up |

A later partial pings you only when FE types the mention in that reply. `@release-bot STATUS` under the job's post reads the live flag. General does not accept the bot.

## Questions or issues

Contact the IT/ERP Administrator or the Director of Technology if the check cannot run twice, the wrong model is filed, or the channel post does not match the folder.
