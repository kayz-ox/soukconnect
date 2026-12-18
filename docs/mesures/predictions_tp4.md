# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(…) |
| Préparer les commandes dans l'ordre d'arrivée | | | O(…) |
| Retrouver un produit par sa référence (SKU) | | | O(…) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(…) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.

## Résultats expérimentaux

Temps médians mesurés en millisecondes :

| n | Recherche linéaire | Index | Vidage avec pop(0) | Vidage avec popleft() |
|---:|---:|---:|---:|---:|
| 1 000 | 0,08460 | 0,00031 | 0,25310 | 0,10370 |
| 10 000 | 1,46788 | 0,00028 | 12,08400 | 1,01050 |
| 100 000 | 21,78060 | 0,00025 | 1723,91540 | 12,10430 |

## Comparaison avec les prédictions

| Opération | Rapport 1 000 → 10 000 | Rapport 10 000 → 100 000 |
|---|---:|---:|
| Recherche linéaire | ×17,35 | ×14,84 |
| Recherche indexée | ×0,90 | ×0,89 |
| Vidage avec pop(0) | ×47,75 | ×142,66 |
| Vidage avec popleft() | ×9,74 | ×11,98 |

La recherche linéaire augmente fortement avec la taille du catalogue,
tandis que la recherche indexée reste pratiquement constante.
La recherche linéaire est environ 257 fois plus lente entre 1 000
et 100 000 produits, contre un facteur théorique de 100.

Les écarts s'expliquent notamment par les effets du cache mémoire
et les variations des conditions d'exécution.

## Pourquoi pop(0) est-il coûteux ?

Chaque appel à pop(0) décale les éléments restants de la liste.
Répéter cette opération pour vider la liste entraîne une complexité O(n²).
À l'inverse, popleft() coûte O(1) par opération, soit O(n) pour vider
entièrement une deque.

## Conclusion

Les mesures confirment globalement les tendances théoriques.
Le choix d'une deque pour les commandes et d'un dictionnaire pour
le catalogue améliore considérablement les performances de SoukConnect.
