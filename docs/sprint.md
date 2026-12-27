# Sprint du TP7

## Objectif du sprint

Faciliter la recherche de produits et permettre aux clients
de sauvegarder leurs produits favoris.

## Backlog du sprint

| US | Titre | Points | Développeur | Relecture | Branche | PR | État |
|---|---|---|---|---|---|---|---|
| US-33 | Recherche par mots-clés | 3 | Mohamed | Auto-relecture et IA | feature/us-33-recherche | #8 | En revue |
| US-34 | Liste de favoris | 1 | Mohamed | Auto-relecture et IA | feature/us-34-favoris | #9 | En revue |

## Definition of Done

- Tests d'acceptation réussis
- Ruff et CI validés
- Quality Gate verte
- Revue de code effectuée
- IA.md à jour

## Daily

| Travail réalisé | Travail restant | Blocage |
|---|---|---|
| Développement et tests des US-33 et US-34 | Revue de code, fusion et résolution du conflit | Aucun |

## Revue de sprint

Les deux fonctionnalités ont été développées et testées.
Les 164 tests passent avec une couverture de 93,64 %.

## Résolution du conflit Git

Un conflit est apparu dans le README après la fusion de
l'US-33. J'ai intégré main dans la branche US-34 et conservé
les deux fonctionnalités avant de relancer les tests.

## Rétrospective

| Commencer | Arrêter | Continuer |
|---|---|---|
| Vérifier les cas limites plus tôt | Attendre la fin pour documenter | Faire des petits commits et tester régulièrement |

## Indicateur DORA

- PR #7 : préparation du sprint.
- PR #8 : recherche par mots-clés.
- PR #9 : liste de favoris, en attente de fusion.

Total prévu après livraison : 3 fusions sur main.
