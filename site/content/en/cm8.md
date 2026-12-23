title: CM8 · Review and debugging
---
**2 March 2027.**

## Objectives

1. link the front-end and back-end notions
2. apply a debugging method
3. find and fix errors by reading code
4. prepare the exam and the project

<!--plan-->
## The question

**How do we debug, and start the project?**

1. The whole picture
2. Bug hunt
3. Project and exam
<!--/plan-->

## Slides

[PDF](cm8-en.pdf)

{{slides:cm8:en}}

<!--examples-->
## Examples of the lecture

<p><a class="download" href="../files/examples-cm8.zip" download>⬇ Download the examples (ZIP) · examples-cm8.zip</a></p>

Open them directly:

- [bug hunt 4, with the mistakes](../examples/cm8/menu-broken.html)
- [bug hunt 4, repaired](../examples/cm8/menu-repaired.html)

In the ZIP: install Flask, run `python app.py`, then open `/broken`, `/repaired`, `/api/best`.

<!--/examples-->

<!--lab-->
## For Friday

TD8: choose your question and your dataset.

- Notions: [Open data and licences](notion-open-data.html), [CSV files](notion-csv.html), [Reading and writing files](notion-python-files.html), [README and project folder](notion-readme.html), [Flask and routes](notion-flask-routes.html), [Templates and static files](notion-templates.html), [Lists of dictionaries](notion-lists-dicts.html)
- Recipes: [Download a file](recipe-download.html), [Filter a CSV file](recipe-clean-csv.html), [A project README](recipe-readme.html), [A Flask app with a template](recipe-flask-app.html)
<!--/lab-->

## Check yourself

<details><summary>A 500 error: where do you look?</summary><p>The Python terminal.</p></details>
<details><summary>A 404 on a fetch: first check?</summary><p>The address of the route.</p></details>
<details><summary>Which changes the look: HTML or CSS?</summary><p>CSS.</p></details>
<details><summary>GET or POST for a search?</summary><p>GET.</p></details>

Next: [TD8](td8.html).
