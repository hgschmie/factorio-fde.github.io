---
title: Guides
description: "Create your first mod or import an existing one, connect modules, and test and package your changes in FDE."
---

{% assign guides = site.data.navigation | where: "path", page.url | first %}
{% for guide in guides.children %}
{% assign article = site.pages | where: "url", guide.path | first %}
## [{{ guide.title }}]({{ guide.path | relative_url }})

{{ article.description }}

{% endfor %}
