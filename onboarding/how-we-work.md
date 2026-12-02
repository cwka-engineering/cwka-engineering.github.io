---
layout: default
title: How We Work ◈
permalink: /onboarding/how-we-work.html
parent: Onboarding
nav_order: 4
---

# How We Work

Interactive map of department responsibilities and collaboration across all ten CWK/DFW departments: Sales, Preconstruction, Project Management, Engineering, Purchasing, Production, Shipping/Receiving, Finance, Human Resources, and Executive.

Click any node to see that department's full responsibility list and top collaboration partners. The **E** node carries a role indicator (small dot) — its panel includes a **Leadership** section (permanent management positions: Senior Director of Business Operations, Director of Technology, Managing FE, Managing PE) and a separate **Transient Designations** section (ad hoc, project-level: Project Advisor, Lead Engineer). The **PUR** and **PROD** nodes note their predecessor names for reference.

> **Deep links** — append a department code as a URL anchor to open directly: `#E`, `#PM`, `#PUR`, `#PROD`, etc.

<link rel="stylesheet" href="{{ '/assets/css/org-viz.css' | relative_url }}">

<script>window.ORG_DATA = {{ site.data.departments | jsonify }};</script>

<div id="org-viz-root"></div>

<script src="{{ '/assets/js/org-viz.js' | relative_url }}" defer></script>
