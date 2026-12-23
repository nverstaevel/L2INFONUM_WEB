title: CM3 · CSS : apparence et mise en page
---
**19 janvier 2027.**

## Objectifs

1. écrire des sélecteurs et prévoir la règle gagnante
2. calculer la taille d’une boîte
3. disposer des éléments avec Flexbox
4. adapter une page avec une media query

<!--plan-->
## La question

**Comment la rendre lisible, aussi sur téléphone ?**

1. Les règles
2. Les boîtes
3. La disposition
<!--/plan-->

## Diapositives

[PDF](cm3-fr.pdf)

{{slides:cm3:fr}}

<!--examples-->
## Exemples du cours

<p><a class="download" href="../files/examples-cm3.zip" download>⬇ Télécharger les exemples (ZIP) · examples-cm3.zip</a></p>

À ouvrir directement :

- [cinéma, page A](../examples/cm3/cinema-a.html)
- [cinéma, page B](../examples/cm3/cinema-b.html)
- [qui est visé ?](../examples/cm3/selectors.html)
- [quelle règle gagne ?](../examples/cm3/specificity.html)
- [les boîtes](../examples/cm3/boxes.html)
- [Flexbox et écrans de téléphone](../examples/cm3/flexbox.html)

<!--/examples-->

<!--lab-->
## Pour vendredi

TD3 : mettre en forme votre page et l'adapter au téléphone.

- Notions : [Règles et sélecteurs CSS](notion-css-rules.html), [Modèle de boîte](notion-css-box.html), [Outils de développement](notion-devtools.html), [Flexbox](notion-css-flexbox.html), [Mise en page adaptative et media queries](notion-css-media.html)
- Recettes : [Page et tableaux lisibles](recipe-clean-style.html), [Barre de navigation adaptative](recipe-nav-bar.html)
<!--/lab-->

## Vérifiez vos acquis

<details><summary>.note ou #about : qui gagne ?</summary><p>#about : un id pèse plus qu’une classe.</p></details>
<details><summary>width 200px, padding 10px, bordure 1px : largeur visible ?</summary><p>222px avec le box-sizing par défaut.</p></details>
<details><summary>Quelle propriété active Flexbox ?</summary><p>display: flex sur le parent.</p></details>
<details><summary>Que signifie @media (max-width: 600px) ?</summary><p>Règles pour les écrans de 600px ou moins.</p></details>

Ensuite : [TD3](td3.html).
