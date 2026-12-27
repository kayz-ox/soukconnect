# Grille de revue de code (TP7)

Fonctionnalités examinées : US-33 et US-34.

| Critère | État | Commentaire |
|---|---|---|
| Lisibilité | OK | Noms explicites et méthodes courtes. |
| Correction | OK | Problème de réindexation corrigé et vérifié par un test de régression. |
| Conception | OK | Index inversé pour la recherche et dictionnaire pour les favoris. |
| Sécurité | OK | Aucun secret détecté dans les modifications. |
| Tests | OK en local | Les sept scénarios d'acceptation passent. |

## Relecture par l'IA

- Recherche : risque de conserver les anciens mots après un renommage.
- Favoris : ajouter des tests pour le retrait d'un produit absent
  et les doublons lorsque la liste est pleine.

## Auto-relecture

J'ai vérifié la gestion des doublons, la limite des 50 favoris
et la recherche sans accents. La relecture par l'IA a également
signalé un problème de réindexation à corriger.

## Corrections effectuées

- Suppression des anciens mots lors du renommage d'un produit.
- Ajout d'un test de régression pour la réindexation.
- Les 164 tests passent après la résolution du conflit.
