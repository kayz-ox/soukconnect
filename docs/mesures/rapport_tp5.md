# Rapport de mesures · TP5

**Binôme** : À compléter
**Date** : 27/12/2026
**Machine** : Intel Core i7-10510U, 16 Go de RAM, Python 3.14.4

## 1. Prédictions

| Opération | Complexité | Temps prédit |
|---|---|---|
| Filtre linéaire | O(n) | 100 unités |
| Arbre binaire (prix aléatoires) | O(log n + k) | Environ 1,67 unité |
| Liste triée + bisect | O(log n + k) | Environ 1,67 unité |
| Construction avec des prix triés | O(n²) | ×4 si n double |

On prévoit que la recherche dans l'arbre et la liste triée
sera plus rapide que le filtre linéaire pour les grandes tailles.
Les estimations supposent un nombre de résultats faible et stable.

## 2. Mesures

| n | Hauteur | Linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0,1158 | 0,0036 | 0,0009 |
| 10 000 | 30 | 1,0504 | 0,0042 | 0,0013 |
| 100 000 | 39 | 12,1260 | 0,0088 | 0,0038 |

![Courbe des performances](courbe_tp5.png)

## 3. Interprétation

En multipliant n par 100, le temps du filtre linéaire est
multiplié par 105, celui de l'arbre par 2,44 et celui de
bisect par 4,22. Les écarts avec les prédictions peuvent
s'expliquer par le cache du processeur et le coût des
comparaisons de Decimal.

Pour l'arbre dégénéré, le temps de construction est multiplié
par environ 4 lorsque n double, ce qui confirme la croissance
quadratique.

Pour rechercher les produits entre 100 et 300 DH, nous
recommandons la liste triée avec bisect, la plus rapide
dans nos mesures. Un arbre équilibré reste intéressant
si les insertions sont fréquentes.

