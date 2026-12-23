---
layout: default
title: Training Videos
permalink: /reference/training-videos.html
parent: Reference
nav_order: 6
corpus_exclude: true
---

# Training Videos

Complete index of engineering training recordings. Each video links to its SharePoint page and the wiki pages that reference it.

> **Recordings can be out of date.** Where a video and the wiki differ, follow the wiki.

{% if site.data['training-videos'].index %}
> **SharePoint library**: [All Training Videos]({{ site.data['training-videos'].index }})
{% endif %}

---

{% assign videos = site.data['training-videos'].videos %}

| # | Video | Wiki Pages | Notes |
|---|-------|------------|-------|
{% for v in videos %}{% assign key = v[0] %}{% assign info = v[1] %}| {{ forloop.index }} | {% if info.url and info.url != "" %}[{{ info.title }}]({{ info.url }}){% else %}{{ info.title }} *(pending)*{% endif %} | {{ info.files }} | {{ info.note | default: "" }} |
{% endfor %}

---

**{{ videos | size }} recordings** indexed. Videos marked *(pending)* are awaiting upload.

To add a new video, update `_data/training-videos.yml` and add a corresponding `[^transcript-KEY]` footnote in the relevant wiki page(s).

---

## Free Rhino courses from McNeel
{: #mcneel-resources}

- [Rhino 8 User Guide](https://docs.mcneel.com/rhino/8/usersguide/en-us/index.htm): interface, navigation and commands
- [Introduction to Rhino 8](https://rhino3d.teachable.com/p/introduction-to-rhino-8): video course covering curves, surfaces, solids and the Gumball
- [Learn Rhino](https://www.rhino3d.com/learn2/): structured courses with chapter quizzes
- [Rhino Level 1 Training Guide](https://docs.mcneel.com/rhino/8/training-level1/en-us/Default.htm): modeling basics, layers, annotation and layouts
- [Rhino Level 2 Training Guide](https://docs.mcneel.com/rhino/8/training-level2/en-us/Default.htm): advanced curves, surfaces and customization
