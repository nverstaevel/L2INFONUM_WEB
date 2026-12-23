title: CM4 · JavaScript et Chart.js
---
**26 janvier 2027.**

## Objectifs

1. lire variables, tableaux, objets et fonctions en JavaScript
2. charger un fichier JSON avec fetch
3. lire et adapter un graphique Chart.js
4. juger de l’honnêteté d’un graphique

<!--plan-->
## La question

**Comment faire un graphique à partir de nos données ?**

1. Juste assez de JavaScript
2. Charger les données
3. Tracer et lire des graphiques
<!--/plan-->

## Diapositives

[PDF](cm4-fr.pdf)

{{slides:cm4:fr}}

<!--examples-->
## Exemples du cours

<p><a class="download" href="../files/examples-cm4.zip" download>⬇ Télécharger les exemples (ZIP) · examples-cm4.zip</a></p>

À ouvrir directement :

- [dans la console](../examples/cm4/console.html)
- [modifier la page](../examples/cm4/page.html)
- [JavaScript n'attend pas](../examples/cm4/wait.html)
- [les deux graphiques](../examples/cm4/charts.html)

Sur votre ordinateur, lancez d'abord `python -m http.server` dans le dossier.

<!--/examples-->

<!--lab-->
## Pour vendredi

TD4 : tracer vos résultats du TD1.

- Notions : [Serveur local](notion-local-server.html), [Bases de JavaScript](notion-javascript.html), [Outils de développement](notion-devtools.html), [fetch : demander des données](notion-fetch.html), [JSON](notion-json.html), [Graphiques avec Chart.js](notion-chartjs.html), [Modifier la page en JavaScript](notion-dom.html), [Choisir et lire un graphique](notion-honest-charts.html)
- Recettes : [Un graphique à partir d'un fichier JSON](recipe-chart-from-json.html)
<!--/lab-->

## Vérifiez vos acquis

<details><summary>const ou let pour une valeur qui change ?</summary><p>let.</p></details>
<details><summary>Que renvoie d’abord fetch ?</summary><p>Une promesse (une valeur qui arrivera plus tard) de réponse ; on la lit avec then.</p></details>
<details><summary>Pourquoi servir la page avec un serveur ?</summary><p>Le navigateur bloque la lecture de fichiers depuis une page ouverte en double-clic.</p></details>
<details><summary>Quel graphique pour une évolution ?</summary><p>Une courbe.</p></details>

Ensuite : [TD4](td4.html).
