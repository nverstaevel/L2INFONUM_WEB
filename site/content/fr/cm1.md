title: CM1 · Web, données ouvertes et fichiers Python
---
**Mardi 5 janvier 2027.**

## Objectifs

Après ce cours, vous savez :

1. décrire ce qui se passe quand un navigateur demande une page ;
2. juger si un jeu de données est réutilisable ;
3. distinguer CSV, JSON et API ;
4. lire un fichier CSV et écrire un fichier JSON en Python.

<!--plan-->
## La question

**Comment obtenir et exploiter des données du web ?**

1. Le fonctionnement du web
2. Les données ouvertes
3. Python sur un fichier de données
<!--/plan-->

## Diapositives

[PDF](cm1-fr.pdf)

{{slides:cm1:fr}}

<!--examples-->
## Exemples du cours

<p><a class="download" href="../files/examples-cm1.zip" download>⬇ Télécharger les exemples (ZIP) · examples-cm1.zip</a></p>

Dans le ZIP, lancez `python filter.py`, `python summary.py`.

<!--/examples-->

<!--lab-->
## Pour vendredi

TD1 : installer Python avec le guide d'installation avant vendredi, puis télécharger et nettoyer le fichier Eurostat, calculer des chiffres.

- Notions : [Terminal et environnement virtuel](notion-terminal-venv.html), [HTTP : requêtes, réponses, codes d'état](notion-http.html), [Lire et écrire des fichiers](notion-python-files.html), [Fichiers CSV](notion-csv.html), [Données ouvertes et licences](notion-open-data.html), [Listes de dictionnaires](notion-lists-dicts.html), [Compréhensions, min, max, sorted](notion-list-tools.html), [JSON](notion-json.html)
- Recettes : [Installer un projet](recipe-venv.html), [Télécharger un fichier](recipe-download.html), [Filtrer un fichier CSV](recipe-clean-csv.html), [Calculer des chiffres et les enregistrer en JSON](recipe-stats-json.html)
<!--/lab-->

## Vérifiez vos acquis

<details><summary>Qui envoie le premier message : le client ou le serveur ?</summary><p>Le client. Un serveur web ne fait que répondre aux requêtes.</p></details>
<details><summary>Que signifie le code d'état 404 ?</summary><p>La ressource est introuvable.</p></details>
<details><summary>Un jeu de données n'indique aucune licence. Pouvez-vous le mettre sur votre site ?</summary><p>Ne le présumez pas. Demandez au producteur ou choisissez un autre jeu.</p></details>
<details><summary>De quel type est une valeur lue dans un CSV ?</summary><p>Du texte (une chaîne). Convertissez avec <code>int()</code> ou <code>float()</code>.</p></details>

Ensuite : [TD1](td1.html).
