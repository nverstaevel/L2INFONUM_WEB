title: CM8 · Révisions et débogage
---
**2 mars 2027.**

## Objectifs

1. relier les notions front-end et back-end
2. appliquer une méthode de débogage
3. trouver et corriger des erreurs à la lecture
4. préparer l’examen et le projet

<!--plan-->
## La question

**Comment déboguer et démarrer le projet ?**

1. La vue d'ensemble
2. Chasse aux erreurs
3. Projet et examen
<!--/plan-->

## Diapositives

[PDF](cm8-fr.pdf)

{{slides:cm8:fr}}

<!--examples-->
## Exemples du cours

<p><a class="download" href="../files/examples-cm8.zip" download>⬇ Télécharger les exemples (ZIP) · examples-cm8.zip</a></p>

À ouvrir directement :

- [chasse aux erreurs 4, avec les erreurs](../examples/cm8/menu-broken.html)
- [chasse aux erreurs 4, réparée](../examples/cm8/menu-repaired.html)

Dans le ZIP : installez Flask, lancez `python app.py`, puis ouvrez `/broken`, `/repaired`, `/api/best`.

<!--/examples-->

<!--lab-->
## Pour vendredi

TD8 : choisir votre question et votre jeu de données.

- Notions : [Données ouvertes et licences](notion-open-data.html), [Fichiers CSV](notion-csv.html), [Lire et écrire des fichiers](notion-python-files.html), [README et dossier de projet](notion-readme.html), [Flask et les routes](notion-flask-routes.html), [Gabarits et fichiers statiques](notion-templates.html), [Listes de dictionnaires](notion-lists-dicts.html)
- Recettes : [Télécharger un fichier](recipe-download.html), [Filtrer un fichier CSV](recipe-clean-csv.html), [Un README de projet](recipe-readme.html), [Une application Flask avec un gabarit](recipe-flask-app.html)
<!--/lab-->

## Vérifiez vos acquis

<details><summary>Erreur 500 : où regarder ?</summary><p>Le terminal Python.</p></details>
<details><summary>404 sur un fetch : que vérifier d’abord ?</summary><p>L’adresse de la route.</p></details>
<details><summary>Qui change l’apparence : HTML ou CSS ?</summary><p>CSS.</p></details>
<details><summary>GET ou POST pour une recherche ?</summary><p>GET.</p></details>

Ensuite : [TD8](td8.html).
