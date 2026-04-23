---
hide:
 - navigation
---
{% set personal = load_data('personal.yaml') %}
# {{ personal.full_name }}, {{ personal.title }}
{% if personal.photo %}![Profile photo]({{ personal.photo }}){ align=right width="35%" }{% endif %}
{{ personal.tagline }}

## About me
{{ personal.about }}

## Contents
<div class="grid cards" markdown>

-   :material-telescope:{ .lg .middle } __Research Experience__

    ---

    Research positions, visits, and projects.

    [:octicons-arrow-right-24: Research Experience](./research.md)

-   :material-book:{ .lg .middle } __Publications__

    ---

    Peer-reviewed publications and other outputs.

    [:octicons-arrow-right-24: Publications](./publications.md)

-   :material-trophy:{ .lg .middle } __Activities and Rewards__

    ---

    Positions, rewards, nominations, and grants.

    [:octicons-arrow-right-24: Activities and Rewards](./activities.md)

-   :material-school:{ .lg .middle } __Education and Teaching__

    ---

    Degrees earned and teaching experience.

    [:octicons-arrow-right-24: Education and Teaching](./education.md)

-   :material-comment:{ .lg .middle } __Dissemination__

    ---

    Conference presentations, invited talks, posters, and more.

    [:octicons-arrow-right-24: Dissemination](./dissemination.md)

</div>

{% if personal.social %}
## Links and Social Media
<div class="grid cards" markdown>

{% if personal.social.google_scholar %}- [:fontawesome-brands-google-scholar: __Google Scholar__]({{ personal.social.google_scholar }}){% endif %}
{% if personal.social.linkedin %}- [:fontawesome-brands-linkedin: __LinkedIn__](https://linkedin.com/in/{{ personal.social.linkedin }}){% endif %}
{% if personal.social.github %}- [:fontawesome-brands-github: __GitHub__](https://github.com/{{ personal.social.github }}){% endif %}
{% if personal.social.orcid %}- [:fontawesome-brands-orcid: __ORCID__](https://orcid.org/{{ personal.social.orcid }}){% endif %}

</div>
{% endif %}
