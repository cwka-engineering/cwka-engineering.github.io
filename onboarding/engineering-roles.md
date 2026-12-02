---
layout: default
title: Engineering Roles & Core Competencies
permalink: /onboarding/engineering-roles.html
parent: Onboarding
nav_order: 3
has_children: true
---

# Overview of Engineering Roles & Core Competencies

> **Related**: [Project Delivery Overview](/onboarding/project-delivery.html) | [Engineer Progression Framework](/onboarding/engineer-progression-framework.html) | [FE Workflow](/workflows/fabrication-engineer/) | [PE Workflow](/workflows/production-engineer/) | [Glossary](/reference/glossary.html)

The Engineering department is responsible for transforming concepts into products by clearly communicating complex information. Engineers analyze data from various sources (drawings, models, specifications) and synthesize it into actionable information.

For definitions of acronyms and terms used in this document, see the [Glossary](/reference/glossary.html).

**Career levels**: Fabrication and Production Engineers are hired and developed as **Engineer I** or **Engineer II** aligned to role needs. Advancement from I to II follows the [Engineer Progression Framework](/onboarding/engineer-progression-framework.html) (merit-based; not automatic with tenure).

**Lead Engineer designation**: In addition to role levels, any engineer may be designated Lead on a given project based on their relevant expertise for that scope. This is an ad hoc project-level assignment, not a permanent title. See [Lead Engineer Responsibilities](/onboarding/lead-engineer.html).

## Engineering Leadership

Above the FE and PE levels, the Managing FE and Managing PE manage people day-to-day. Two other roles shape how engineering runs: the Senior Director of Business Operations, who is concerned with labor budgets and schedules, and the Director of Technology & Computational Design, who owns the systems and software engineering works in. Full job descriptions are held by HR; this is a summary. The Director of Technology, Managing FE, and Managing PE hold a standing **weekly three-way strategy call** to coordinate across FE/PE pipeline handoffs, systems priorities, and cross-site alignment.

*Current as of 2026-12-01. There is no longer a Director of Engineering role; its responsibilities are divided among the roles below.*

### Senior Director of Business Operations

Reports to the CEO.

- The Managing FE and Managing PE report to this role, as does the Master Scheduler.
- Primarily concerned with labor budgets and schedules across the department.
- Supports the managing engineers on hiring, annual reviews, and promotions (see [Hiring, reviews, and promotions](#hiring-reviews-promotions)).

### Director of Technology & Computational Design

Reports to the CEO. Has no direct reports.

A technical leadership role. It leads through the systems, standards, and tools the department works in, not through managing the department's people, schedule, or delivery, which belong to engineering management.

- **Engineering software stack.** Owns the Engineering Toolkit, the FE release diagnostic tool, this wiki and its assistant, the scheduling and labor-reporting platform, and the translation and integration tools that connect them. Has final authority over the systems and software Engineering works in. These responsibilities do not transfer to the managing engineers.
- **Integration, automation, and AI.** Leads this work across all departments, not only Engineering, and extends proven tools to other departments as they need them.
- **ERP and integrations.** Leads the integration roadmap with the IT/ERP Administrator, who owns the ERP and office software stack. This role owns the engineering tools and the automations built on them.
- **Scheduling, capacity, and reporting.** Owns the scheduling platform and the reporting built on it, including weekly labor and throughput figures and forward capacity views.
- **Workflow partnership.** Works closely with engineering management on how and where engineering does its work, including standards, release processes, and the split of work between internal staff and outside vendors.
- **Computational design.** The department's seniormost computational expert. Leads the computational scope on the most demanding projects, builds depth in the computational design team, and engages directly with engineering work as a teaching and capability-building activity.
- **Standard products and configurators.** Captures construction knowledge in standard libraries and configurators, starting with casework.
- **Bid-stage review and representation.** Supports Preconstruction with technical review of computation-heavy proposals, and represents the company's computational fabrication work externally.
- Maintains a direct relationship with a small number of senior engineers who take on **012 ENG Dept Improvement** work (toolkit development, standards authorship, SOP writing, R&D) as departmental technical contributors — an informal, individually-assigned relationship, not a formal designation — assigning and overseeing that work in coordination with the relevant managing engineer.

### Hiring, reviews, and promotions
{: #hiring-reviews-promotions}

The managing engineers make hiring, annual review, and promotion decisions for their teams, with the support of the Senior Director of Business Operations. The CEO must approve every hire, firing, and promotion.

### Managing Fabrication Engineer

Reports to the Senior Director of Business Operations.

- Primary people manager and day-to-day technical authority for the FE team; first escalation point for technical and workflow questions.
- Owns the FE schedule (weekly scheduling meetings, staff rebalancing) and tracks FE labor budget performance; coaches and develops FE staff.
- First-line technical resource on **established** build strategies — novel build-strategy questions still escalate to the PA.
- Does **not** pre-approve individual FE releases (that stays engineer-driven via the diagnostic tool and checklist); focuses instead on process consistency, recurring-failure pattern recognition, and escalation on genuinely ambiguous release situations. The diagnostic tool automates most checklist items, and the Lead Engineer's informal pre-review (see [Lead Engineer Responsibilities](/onboarding/lead-engineer.html)) covers much of the judgment-dependent remainder.
- Pushes PMs, PAs, Production, and Sales for information engineers need to keep working, reassigning staff rather than letting them stall; establishes clear specifications with Leads/PMs at project launch and enforces the PA working session requirement.
- Flags design changes during rework that warrant a Change Order rather than absorbing scope into the engineering budget; surfaces gaps or conflicts in existing standards observed in daily work for the Director of Technology to synthesize into wiki/toolkit updates.

### Managing Production Engineer

Reports to the Senior Director of Business Operations.

- Primary people manager and day-to-day technical authority for the PE team across both manufacturing sites.
- Primary measure for this role is throughput and schedule performance — labor budget is secondary (the reverse emphasis from the Managing FE role).
- Leads cross-site PE alignment; first escalation point for CAM and production-package questions.
- PE intake QC (material layers match BOM, part names match shipping components, clean geometry, correct quantities) is performed by individual PEs as routine practice, not as a management sign-off — see [Model Processing](/workflows/production-engineer/processing.html#how-to-run-accuracy-checks).
- Owns and maintains the department's policy for handling FE release errors discovered during PE processing (fix-release-inform vs. unrelease-inform-halt) — calibrating between upstream friction that slows PE throughput and the downstream cost of releasing bad work. The specific criteria for choosing between the two aren't yet documented in this wiki.
- Maintains active engagement with Job Captains and Production Managers at both sites so floor issues feed back into PE workflow improvements; confirms PE scope is clearly defined with Leads and PMs at project launch.
- Tracks FE Released throughput by site and coordinates with the Managing FE on reach-upstream opportunities when FE bottlenecks threaten PE utilization.

## Fabrication Engineer (FE)

Focuses on developing design engineering (DE) geometries into fabrication-ready geometries. The end goal is models that are manageable in programming and can be assembled after fabrication.

**Shared expectations (all FE levels)**

- Create shop drawings that describe material, hardware, size, build strategy, and shipping components.
- Ensure material, hardware, and outside-vendor scope are ordered and received before approval where applicable.
- Pick up redlines from approved drawing sets and update shop drawings.
- Produce a clean PE handoff file, shipping component list, and meet Epicor release expectations ([FE to PE Release](/workflows/fe-to-pe-release.html)): Field Dimensions Received, Shop Drawings Approved, BOM Complete, and the full pre-release checklist.

### Fabrication Engineer I

Core contributor: executes fabrication-level 3D and 2D with **minimal oversight** once onboarded; partners with PMs and senior engineers; tracks time accurately and respects labor budgets; contributes observations to improve workflows.

### Fabrication Engineer II

Senior contributor and **formal mentor**: leads complex modeling and client/PM-facing technical contact on significant work; solves hard geometry, data, or workflow problems (e.g. advanced parametric workflows); **mentors FE Is** on quality, time entry, and budgets.

## Production Engineer (PE)

Handles program-related toolpaths, reference geometries, and information needed to fabricate jobs on the floor.

**Shared expectations (all PE levels)**

- Assemble the production release package: Master Parts List, Lay-up Summary, CAM outputs as required.
- Take the PE Rhino file from FE as the working production file; produce a cleaned **_SHOP** model when needed.
- Place FE shop drawings in **Production_Drawings** and production SKs/cut sheets for CNC.

### Production Engineer I

Core execution: develops **3- and 5-axis** CNC programs and fixtures with increasing independence; supports operators; documents best practices; tracks time and budgets accurately.

### Production Engineer II

Senior expert and **mentor**: leads **complex production runs** and advanced CAM/fixture strategy; mentors PE Is; drives measurable workflow improvements; troubleshoots critical floor issues.

## General Engineer Competencies

### Production Deliverables
Create high-fidelity 3D/parametric modeling and drafting deliverables. Improve information transfer to clients and shop.

### Field Coordination
Gather field dimensions, conduct laser scans, perform site visits, document conditions, generate reports, and coordinate with Project Managers (PMs), Construction Managers, and Installers.

### Process Management
Work with PMs to meet project and production goals, reimagine workflows, own processes and products, and proactively provide solutions.

### Time Management
Develop reliable deliverable schedules, make timely decisions, track hours/progress against budget, and escalate significant challenges.

### Accountability
Clearly state actions and their purpose, proactively identify problems, effectively communicate solutions, deliver results positively, and collaborate with peers.

## Engineering Assistant (EA) — Not a Current Hiring Path

A dedicated Engineering Assistant position is not expected to be hired going forward. Most of this scope — Epicor materials database management, job creation (primary, sample, mockup, manufacturing), and job scheduling — has moved to the **Master Scheduler**, a role in the Operations department, not Engineering. Engineers still track any associated labor under the existing EA-labeled Indirect codes where applicable. For where the Master Scheduler's work touches Engineering's, see [Adjacent Roles & Interfaces](/reference/adjacent-roles/#master-scheduler); for their full Epicor procedures, see [Master Scheduler Procedures](/reference/adjacent-roles/master-scheduler.html).
