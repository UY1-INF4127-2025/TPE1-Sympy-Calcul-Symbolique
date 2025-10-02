# TPE : Calcul Symbolique et Utilisation avec Sympy pour l'Optimisation

**Cours :** Techniques d'optimisation  
**Niveau :** Master 1 Science des Données  
**Université :** Université de Yaoundé 1  
**Année académique :** 2025-2026

## Description du Projet

Ce projet a pour objectif d'illustrer l'application du calcul symbolique à la résolution de problèmes d'optimisation sans contrainte. Nous utilisons la bibliothèque Python `Sympy` pour trouver et caractériser les points critiques d'une fonction à plusieurs variables.

L'optimisation mathématique est au cœur de nombreuses applications en science des données, notamment dans l'entraînement des modèles d'apprentissage automatique (par ex. la minimisation d'une fonction de coût).

## Méthodologie

La démarche suivie est une méthode classique d'analyse en optimisation :

1.  **Définition de la fonction :** Nous choisissons une fonction $f(x, y)$ à optimiser.
2.  **Calcul du Gradient :** Nous utilisons `Sympy` pour calculer symboliquement le gradient de la fonction, noté $\nabla f$.
    $$
    \nabla f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{pmatrix}
    $$
3.  **Recherche des Points Critiques :** Les points critiques sont les points $(x_0, y_0)$ où le gradient s'annule. Nous résolvons le système d'équations :
    $$
    \nabla f(x, y) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}
    $$
4.  **Calcul de la Matrice Hessienne :** Pour déterminer la nature de ces points critiques, nous calculons la matrice Hessienne $H(f)$, qui est la matrice des dérivées secondes.
    $$
    H(f) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix}
    $$
5.  **Classification des Points Critiques :** Pour chaque point critique, nous évaluons la Hessienne et appliquons le test des dérivées secondes :
    * Si le déterminant de H est positif et $\frac{\partial^2 f}{\partial x^2} > 0$, c'est un **minimum local**.
    * Si le déterminant de H est positif et $\frac{\partial^2 f}{\partial x^2} < 0$, c'est un **maximum local**.
    * Si le déterminant de H est négatif, c'est un **point selle**.
    * Si le déterminant de H est nul, le test n'est pas concluant.

## Outils

* **Langage :** Python 3
* **Bibliothèque :** Sympy

## Fichiers du Projet

* `src/tpe_optimisation_sympy.py` : Contient le code source Python qui implémente la méthodologie.
* `doc/MATRICULE-PRENOM-NOM.md` : Contient le cahier de suivi individuel du projet.
