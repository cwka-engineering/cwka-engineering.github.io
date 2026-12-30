---
layout: default
title: Project Delivery Overview
permalink: /onboarding/project-delivery.html
parent: Onboarding
nav_order: 5
has_children: true
mermaid: true
corpus_tags: [general, pm]
---
# Project Delivery Overview – Engineering Workflow

> **Related**: [Engineering Roles](/onboarding/engineering-roles.html) | [Adjacent Roles & Interfaces](/reference/adjacent-roles/) | [FE Workflow](/workflows/fabrication-engineer/) | [PE Workflow](/workflows/production-engineer/) | [FE to PE Release](/workflows/fe-to-pe-release.html)

This document provides a high-level overview of the complete engineering workflow from project assignment through closeout.

## Information and artifact flow
{: #information-artifact-flow}

> This diagram shows the communication and handoff sequence between roles, from contract award through PE release. For procedural detail, use the phase sections below and the linked workflows—not this figure alone.

```mermaid
sequenceDiagram
    participant Pre as Precon
    participant PM as Project Mgmt
    participant MS as Master Scheduler
    participant FE as Fabrication Eng
    participant CL as Client / Arch
    participant PE as Prod Eng

    Pre->>PM: Contract awarded + working set
    Pre->>FE: Kickoff handoff
    MS->>FE: Epicor — jobs / ops / materials

    Note over FE: Review contract documents
    Note over FE: PA working session — build strategy, before modeling

    FE->>PM: RFI (info gap identified)
    PM->>CL: RFI
    CL->>PM: RFI response
    PM->>FE: RFI response

    opt Out-of-scope response
        PM->>CL: Change Request
        CL->>PM: Change Order
        PM->>FE: CO scope
    end

    Note over FE: Model · drawings · BOM · SC list · takeoffs

    loop Submittal cycle
        FE->>PM: Shop drawings on the submittal card
        Note over PM: PM reviews this package, then sends it
        PM->>CL: Transmittal
        CL->>PM: Markups
        PM->>FE: Redline direction
    end

    Note over CL,PM: Submittal approved
    Note over FE: PA Approved — build strategy signed off

    FE->>PE: FE to PE release
    Note over PE: Programming · CNC
```

- **Master Scheduler** work (job creation, part creation, scheduling) feeds the same Epicor project context FE and PE use—see [Adjacent Roles & Interfaces](/reference/adjacent-roles/#master-scheduler).
- **FE → PE** is the controlled handoff from fabrication-ready data to production programming; see [FE to PE Release](/workflows/fe-to-pe-release.html).

## Phase 1: Project Assignment & Initial Setup (Pre-Contract & Design Engineering Initiation)

### Engineering receives a new scope of work

*   FEs check assignments via Epicor → Submittal Dashboard
    
*   Clocking into jobs:
    
    *   General: PROJ.ENG (Design, Fabrication, Coordination, Meetings)
        
    *   Specific: E1085.015 Submittal
        

### Access project files

*   "AWARDED" → "1234\_SOME PROJECT NAME" → "03 ENGINEERING"
    

### Retrieve incoming documents from 01\_INCOMING\_Documents

*   00\_Contract\_Drawings\_from\_Precon
    
*   01\_Addendum\_Drawings\_Post\_Contract
    
*   02\_Working\_Set
    
*   03\_Spec\_Sheets ("Cut Sheets")
    
*   04\_Coordination\_Documents (AdjacentSub, Laser Scans)
    

### Rhino Template Setup

*   Pull from internal templates → Save to 02\_WORKING\_Drawings\_Models/01\_FE\_Models/PROJ.JOB\_ScopeDescription
    
*   Rename: 1094.002\_FE.3dm
    

### Design Engineering (DE) Phase

*   Convert approximate geometries → precise geometries
    
*   Develop build strategies, assembly details, and SKs for client review
    
*   Use nominal dimensions pre-contract award
    

## Phase 2: Fabrication Engineering (FE) – Core Work

### Toolkit & Setup

*   Launch Engineering Toolkit (Grasshopper)
    
*   Log into Epicor via toolkit
    
*   Pull DFW/CW payload
    
*   Restore model/layout space
    
*   Control drawing variables (project, job, client, quantity, date, initials)
    
*   Populate Project (T00) and Schedules (G00) pages
    

### Modeling Standards & Drafting Standards

*   Use parent layers: CWKA-PRECON, CWKA-DE, CWKA-FE, CWKA-PE
    
*   Sublayers: IN-2D, IN-3D, CON, PUR, MFG
    
*   Drawing geometry → 00\_CWKA-DWG layer
    

### Material Tagging

*   Format: MaterialCode## (e.g., PLY01)
    
*   Entered in Project Transmittal Log
    

### Scribes & Named Positions

*   Copy finished geometry → CWKA-PE > REF
    
*   Use Named Positions for exploded views
    

### Referencing Geometry

*   Use Insert → Linked → Layer style: Active
    
*   Choose:
    
    *   Block Instance for fixed geometry
        
    *   Individual Objects for editable parts
        

### Sections & Hatches

*   Use Rhino 8 clipping plane tool
    
*   Hatch settings:
    
    *   Pattern: per material
        
    *   Color: black
        
    *   Background: white
        
    *   Scale: 3–5
        
    *   Rotation: adjustable
        

### Manufactured Parts (MFG)

*   Naming: ProjectNumber.MFGCode.PartNumber (e.g., 1001.WC.00001)
    
*   Types: linked blocks, embedded blocks, or layer-integrated
    

### Material Thickness

*   Nominal thickness (e.g., ¾" plywood = 0.72")
    
*   Solid wood: design thickness
    

### Lay-up Material Code

*   Format: PRE\_438\_331\_7\_19 → used as layer name
    

### Solid Body Parts

*   Must be closed, manifold polysurface
    
*   Includes faces, backers, edgebanding
    
*   Exceptions: post-lam, curved/notched edges
    

### Part Sizing

*   Fit within BOM'd material
    
*   Adjust for sheet sizes (e.g., 4'x8', 4'x10')
    

### Painted MDF

*   Apply paintable edgebanding if edges exposed
    

### Part Naming & BOM

*   Assign Shipping Component numbers (e.g., SC005)
    
*   Use Modeling Toolkit:
    
    *   Generate part names
        
    *   Store attributes: thickness, length, width, depth, area, volume
        
    *   Ensure correct naming format
        
*   BOM material & hardware in Epicor
    
*   Use auto-BOM feature:
    
    *   Refine with scrap %
        
    *   Export for Epicor
        
*   Nesting:
    
    *   1D for sticks
        
    *   2D for sheets
        
*   Export Master Parts List (Excel)
    

### Shop Drawings & Submittal

*   Finalize drawings with material, hardware, size, strategy
    
*   Submit the [Submittal Approval Request form](https://airtable.com/app2X7JU998GzDUWj/pagn7ycolnWjLu5ra/form) in Releases & Requests. Attach the PDF, or a Box link that opens the PDF
    
*   The form files the package in 00_Internal_Review and sends the approval cards: the Project Advisor first, the project's PM last. The cards are this drawing package. The PM's approval files it, before the PM sends the set.
    
*   Build strategy was reviewed earlier, with the Project Advisor, in the working session before modeling. The sign-off is **PA Approved**, checked before release.
    
*   On approval the file is copied to 01_Outgoing. The PM still sends it to the client
    
*   Drawing-package status in Epicor is written by the flow. See [Submittal Review](/workflows/fabrication-engineer/submittal-review.html)
    

### Solid Wood Components (WC Jobs)

*   Lookup next WC number
    
*   Set UOM: EA or LF
    
*   Create 1-page WC drawing
    
*   BOM WC part to job
    
*   Submit the Job Request Form (see [Job Requests](/tools/releases-and-requests/job-requests.html))
    
*   Notify Production Planner if quantity changes
    

### Epicor Updates

Check:

*   "Engineering Complete"
    
*   "Field Dimensions Received"
    
*   "Shop Drawings Approved"
    
*   "BOM Complete"
    
*   "PA Approved"
    

## Phase 3: FE Release to Production Engineering (PE Handoff)

> **For detailed step-by-step instructions, see** [FE to PE Release Step by Step SOP](/workflows/fe-to-pe-release.html)**.**

Ensure:

*   Build strategy is signed off. **PA Approved** is checked where the project uses it. That review is the working session before modeling and the work with the lead, and it is settled before this handoff.
    
*   All material/hardware/vendor work BOM'd, ordered, received
    
*   All parts named correctly
    
*   Redlines picked up
    
*   Finalized shop drawings
    

*   Paste shipping components into UD40 (UD37 for a CMG list)
    
*   Save the clean PE model in 01_FE_Models
    
*   Submit the [FE to PE Release form](https://airtable.com/app2X7JU998GzDUWj/pagcyNfJ6zPtbXXbv/form), one job. See [FE to PE Release](/workflows/fe-to-pe-release.html)
    
*   The form copies the handoff into Fabrication_Handoff and posts it in FE to PE Releases
    
*   Released in Epicor is set only when the form's gates pass
    
*   Copy ancillary documents, such as a veneer takeoff or a hardware cut sheet, into Fabrication_Handoff by hand
    

## Phase 4: Production Engineering (PE) Phase

*   The handoff is already in Fabrication_Handoff. The form filed the PE model and the shipping-components workbook there. PE works in Production_Files and Production_Drawings
    
*   Copy & rename:
    
    *   Master Parts List template
        
    *   Lay-Up Summary template
        
*   Create SHOP model (purge FE geometry)
    
*   Layer: 04\_CWKA-PE > MACHINING
    
*   Use GH scripts:
    
    *   Lay Flat, Open Nest, Sheet Pairing, Geometry Creation
        
    *   Part List, Sheet Name Text, Part Name Text, SK Creation
        
*   Check model:
    
    *   Material layers, named parts, duplicates, bad objects
        
    *   Open polysurfaces, scribes, quantity match, machining
        
*   Create:
    
    *   Master Parts List (no MT parts)
        
    *   Hardwoods List
        
    *   Lay-Up Summary (if needed)
        
*   Place:
    
    *   Shop drawings, CNC SKs, WATERJET SKs → Production Drawings
        
    *   Mastercam files → Mastercam Files
        
    *   Rhino exports → Rhino Files
        
    *   Posted programs → machine folders
        
*   Program machines (Mazak, Weeke)
    
*   Check "Programming complete" in Epicor
    

## Phase 5: Project Closeout (Samples)

*   PM completes Sample Request form
    
*   BOM nonstandard substrate → SMP job → mark "RTP"
    
*   Scheduler/PE prints Epicor Job Traveler
    
*   Finish Dept creates samples
    
*   PM scans samples → saves in project folder
    
*   PM completes Letter of Transmittal → sends to Shipping Manager
    
*   Track approval → update TRA log & Epicor status
    
*   Mark SMP job as "Production Complete" in Epicor