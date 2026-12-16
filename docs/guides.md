---
title: Guides
description: "Start with one mod in its own project, then connect two mods in IntelliJ. You can also import an existing mod, debug it and build a release ZIP."
---

{% assign guides = site.data.navigation | where: "path", page.url | first %}
{% for guide in guides.children %}
{% assign article = site.pages | where: "url", guide.path | first %}
## [{{ guide.title }}]({{ guide.path | relative_url }})

{{ article.description }}

{% endfor %}
