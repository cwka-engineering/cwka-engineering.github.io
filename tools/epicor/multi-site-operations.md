---
layout: default
title: Multi-Site Operations
permalink: /tools/epicor/multi-site-operations.html
parent: Epicor Usage
grand_parent: Tools
nav_order: 7
---

# Multi-Site Operations

CWK and Digifab Shop (DFW) operate as two distinct sites in the Epicor ERP system. This has practical consequences you will encounter daily.

> **Related**: [Epicor Usage](/tools/epicor/) | [Time Entry](/tools/time-entry.html) | [Part Management](/tools/epicor/part-management.html)

## Switching Sites
{: #how-to-switch-sites}

1. Click the **user icon** (bottom left of Epicor).
2. Select **Company**.
3. Choose the site (CWK or Digifab).
4. **Refresh the page** — the loading bar does not trigger a full refresh of the homepage cards.

Always refresh after switching. Failure to refresh can show stale data from the previous site.

## Site-Specific Behavior

### Dashboard Cards
- Cards labeled **CW** or **DF** are site-specific — they only open when logged into the corresponding site.
- Cards labeled **Global** open only when logged into **CWK**.
- Cards **without** a label work from either site.

### Submittal Dashboard
Must launch from the **CW site** but includes assignments from **both** sites.

### Production Report
- **Global Production Report**: Read-only, shows all open jobs from both sites.
- **Site-Specific Production Reports**: Updatable, but only for one site at a time.

### Time Entry
Time entry must be performed **per site**. You cannot enter hours for both Colorado and New York projects in a single batch. At minimum, you will need one bulk entry per site per week.

### Part Synchronization
- **General materials (GM)** are created on the Colorado company first. The site push-pull brings a new GM part to New York on a weekday schedule (8:00 AM, 12:00 PM, and 5:00 PM MST, each push followed by its pull five minutes later), and the scheduler can also run it on demand. The request thread says when the part is active in both companies. See [Part Management](/tools/epicor/part-management.html).
- **Project-specific materials** are not synced — create them on the correct site.
- Best practice: always create and verify parts on the **Colorado** version first.

## Common Gotchas

See [Common Mistakes — Multi-site slip-ups](/reference/common-mistakes.html#multi-site-slip-ups).
