title: CM4 · JavaScript and Chart.js
---
**26 January 2027.**

## Objectives

1. read variables, arrays, objects and functions in JavaScript
2. load a JSON file with fetch
3. read and adapt a Chart.js chart
4. judge whether a chart is honest

<!--plan-->
## The question

**How do we make a chart from our data?**

1. Just enough JavaScript
2. Loading data
3. Drawing and reading charts
<!--/plan-->

## Slides

[PDF](cm4-en.pdf)

{{slides:cm4:en}}

<!--examples-->
## Examples of the lecture

<p><a class="download" href="../files/examples-cm4.zip" download>⬇ Download the examples (ZIP) · examples-cm4.zip</a></p>

Open them directly:

- [in the console](../examples/cm4/console.html)
- [change the page](../examples/cm4/page.html)
- [JavaScript does not wait](../examples/cm4/wait.html)
- [the two charts](../examples/cm4/charts.html)

On your computer, start `python -m http.server` in the folder first.

<!--/examples-->

<!--lab-->
## For Friday

TD4: chart your TD1 results.

- Notions: [Local server](notion-local-server.html), [JavaScript basics](notion-javascript.html), [Developer tools](notion-devtools.html), [fetch: asking for data](notion-fetch.html), [JSON](notion-json.html), [Charts with Chart.js](notion-chartjs.html), [Changing the page from JavaScript](notion-dom.html), [Choosing and reading a chart](notion-honest-charts.html)
- Recipes: [A chart from a JSON file](recipe-chart-from-json.html)
<!--/lab-->

## Check yourself

<details><summary>const or let for a value that changes?</summary><p>let.</p></details>
<details><summary>What does fetch return first?</summary><p>A promise (a value that arrives later) of the response; use then to read it.</p></details>
<details><summary>Why serve the page with a server?</summary><p>The browser blocks file reads from a double-clicked page.</p></details>
<details><summary>Which chart for a change over time?</summary><p>A line chart.</p></details>

Next: [TD4](td4.html).
