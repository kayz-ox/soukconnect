# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel.
INNIA · Université Hassan 1er · Settat.

## Auteur

| Nom | Compte GitHub |
|---|---|
| AIT ARKONTE Mohamed | [@kayz-ox](https://github.com/kayz-ox) |

Projet réalisé individuellement (monôme). L'auteur assure le développement,
les tests, la revue de code et la documentation.

## Présentation

SoukConnect permet aux clients de découvrir les produits des coopératives
marocaines, de consulter un catalogue, de constituer un panier, de passer
une commande et de poser des questions à un assistant client.

![Boutique SoukConnect](docs/boutique_tp8.png)

## Fonctionnalités

- Catalogue de 12 produits de démonstration et 4 coopératives.
- Gestion des produits en stock, numériques et sur mesure.
- Recherche par mots-clés, catégorie et intervalle de prix.
- Gestion du panier et des commandes.
- Paiement simulé par carte, virement, mobile ou à la livraison.
- Gestion des codes promotionnels dans le domaine métier.
- Liste de favoris limitée à 50 produits dans le domaine métier.
- Alertes de stock bas après paiement.
- API REST documentée avec OpenAPI.
- Interface web en HTML, CSS et JavaScript.
- Assistant client RAG avec citation des sources.

## Choix de la pile technique (mini-ADR)

### Décision

Utiliser FastAPI pour exposer le domaine métier développé en Python
pendant les TP précédents.

### Justification

- Réutilisation des classes métier développées depuis le TP2.
- Validation des données avec Pydantic.
- Génération automatique de la documentation OpenAPI.
- Intégration de l'assistant IA dans le même environnement Python.
- Tests d'intégration avec pytest et TestClient.

### Conséquences

Le domaine métier conserve ses montants en Decimal.
L'API expose les prix en centimes entiers conformément au contrat
de l'atelier A5 en NestJS.

Par exemple, 149,90 DH sont représentés par 14990 dans les réponses JSON.

## Installation

### Prérequis

- Python 3.12 ou supérieur
- Git
- Un navigateur web

### Cloner le dépôt

```bash
git clone https://github.com/kayz-ox/soukconnect.git
cd soukconnect
python -m venv .venv
```

### Activer l'environnement virtuel

Sous Windows avec PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

Sous Linux ou macOS

```bash
source .venv/bin/activate
```

### Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

## Lancement

| Objectif | Commande |
|---|---|
| Démarrer l'application | `uvicorn soukconnect.api:app --reload` |
| Exécuter les tests | `python -m pytest` |
| Mesurer la couverture | `python -m pytest --cov` |
| Générer le rapport HTML | `python -m pytest --cov --cov-report=html` |
| Vérifier le code | `ruff check .` |
| Vérifier le formatage | `ruff format --check .` |
| Évaluer l'assistant | `python -m mesures.evaluer_assistant` |
| Lancer les mesures du TP5 | `python -m mesures.bench_tp5` |

Une fois le serveur lancé, ouvrir les pages suivantes.

- [Boutique SoukConnect](http://127.0.0.1:8000/)
- [Documentation Swagger](http://127.0.0.1:8000/docs)
- [Documentation ReDoc](http://127.0.0.1:8000/redoc)
- [Contrat OpenAPI](http://127.0.0.1:8000/openapi.json)

## API REST

Toutes les routes utilisent le préfixe `/api/v1`.

| Méthode | Ressource | Action | Succès | Erreurs principales |
|---|---|---|---|---|
| GET | `/produits` | Lister et filtrer | 200 | 422 |
| GET | `/produits/{sku}` | Consulter un produit | 200 | 404 |
| GET | `/categories` | Consulter les catégories | 200 | — |
| POST | `/paniers` | Créer un panier | 201 | 422 |
| GET | `/paniers/{panier_id}` | Consulter un panier | 200 | 404 |
| POST | `/paniers/{panier_id}/lignes` | Ajouter un produit | 200 | 404, 409, 422 |
| DELETE | `/paniers/{panier_id}/lignes/{sku}` | Retirer un produit | 200 | 404 |
| POST | `/commandes` | Commander et payer | 201 | 400, 402, 404, 409, 422 |
| GET | `/commandes/{numero}` | Consulter une commande | 200 | 403, 404 |
| POST | `/commandes/{numero}/expedition` | Expédier une commande | 200 | 404, 409 |
| DELETE | `/commandes/{numero}` | Annuler une commande | 204 | 404, 409 |
| POST | `/assistant/questions` | Interroger l'assistant | 200 | 422 |

### Exemple de recherche

```http
GET /api/v1/produits?prixMax=30000
```

Cette requête retourne les produits dont le prix ne dépasse pas 300 DH,
triés par prix croissant.

### Exemple de question

```http
POST /api/v1/assistant/questions
Content-Type: application/json

{
  "question": "Puis-je payer en espèces ?"
}
```

La réponse contient les champs `reponse`, `sources` et `score`.

## Architecture

```mermaid
flowchart TD
    A[Interface HTML CSS JavaScript] -->|fetch JSON| B[API FastAPI]
    B --> C[DTO Pydantic]
    B --> D[Services métier]
    B --> E[Assistant RAG]
    D --> F[Produit Panier Commande Paiement]
    D --> G[Dépôts en mémoire]
    D --> H[Bus d'événements]
    H --> I[Alertes de stock]
    E --> J[Documents FAQ]
```

### Design patterns utilisés

| Pattern | Application |
|---|---|
| Strategy | Remises et générateurs de réponses |
| Factory | Création des moyens de paiement |
| Facade | Orchestration avec ServiceCommande |
| Observer | Alertes de stock après paiement |
| Command | Annulation des actions du panier |
| Composite | Arbre des catégories |
| Repository | Dépôts de paniers et de commandes |
| DTO | Transfert et validation des données de l'API |

## Travail du TP7

Les deux user stories choisies pour le sprint individuel sont les suivantes.

| User story | Fonctionnalité | Pull request |
|---|---|---|
| US-33 | Recherche par mots-clés avec index inversé | [#8](https://github.com/kayz-ox/soukconnect/pull/8) |
| US-34 | Liste de favoris sans doublons | [#9](https://github.com/kayz-ox/soukconnect/pull/9) |

La préparation du sprint a été intégrée dans la
[PR #7](https://github.com/kayz-ox/soukconnect/pull/7).

L'US-32, nécessaire au fonctionnement du TP8, a été implémentée
séparément avec l'aide de ChatGPT à partir des critères d'acceptation
et des tests fournis dans le support du TP7.

- [Documentation du sprint](docs/sprint.md)
- [Grille de revue de code](docs/revue-de-code.md)

## Interface web

L'interface communique avec l'API REST grâce à fetch.

### Commande et paiement

Exemple de commande de deux huiles d'argan cosmétiques à 149,90 DH.

| Élément | Montant |
|---|---:|
| Sous-total | 299,80 DH |
| Livraison | 35,00 DH |
| Total | 334,80 DH |

Le paiement est simulé. Utiliser exclusivement des données de test.

![Confirmation de commande](docs/commande_tp8.png)

### Communication entre le navigateur et l'API

![Requêtes réseau](docs/reseau_tp8.png)

![Réponse JSON](docs/reponse_json_tp8.png)

## Assistant client RAG

L'assistant recherche les informations dans quatre documents Markdown.

- [Livraison](donnees/faq/livraison.md)
- [Retours et remboursements](donnees/faq/retours.md)
- [Paiement](donnees/faq/paiement.md)
- [Coopératives](donnees/faq/cooperatives.md)

### Fonctionnement

1. Découpage des documents par section.
2. Normalisation des mots et suppression des mots vides.
3. Indexation des passages avec TF-IDF.
4. Classement par similarité cosinus.
5. Génération d'une réponse extractive accompagnée de sa source.

L'assistant fonctionne hors ligne avec le générateur extractif.
Un générateur local Ollama est également disponible dans le code.

Un seuil de pertinence de 0,12 permet de refuser les questions
insuffisamment couvertes par la documentation.

Un filtre écarte les passages contenant certains motifs d'injection
d'instructions.

![Assistant client](docs/assistant_tp8.png)

### Amélioration sans régression

Question étudiée pendant le TP8

> Puis-je retourner un tapis ?

La réponse initiale indiquait le délai général de sept jours
sans préciser l'exception concernant les tapis sur mesure.

La FAQ a été enrichie pour distinguer les tapis standards
des tapis fabriqués sur mesure.

Un test de non-régression a été ajouté avant la correction,
puis la question a été intégrée au jeu d'évaluation.

#### Avant amélioration

![Assistant avant amélioration](docs/assistant_avant_tp8.png)

#### Après amélioration

![Assistant après amélioration](docs/assistant_apres_tp8.png)

### Résultats de l'évaluation

| Indicateur | Avant | Après sur les mêmes cas | Jeu final |
|---|---:|---:|---:|
| Nombre de questions | 14 | 14 | 15 |
| hit@1 | 86 % | 86 % | 87 % |
| hit@3 | 100 % | 100 % | 100 % |

Le score de similarité de la question sur le retour d'un tapis
est passé de 0,341 à 0,425.

Les indicateurs de recherche sont restés stables sur les 14 questions
initiales. La nouvelle question obtient la bonne source en première
position.

Le jeu final contient 15 questions, dont 13 retrouvent la source attendue
en première position et 15 parmi les trois premières.

Les métriques hit@1 et hit@3 évaluent le classement des sources.
Les tests de contenu complètent cette évaluation.

[Jeu d'évaluation](donnees/eval_assistant.json)

## Tests et qualité du code

### Résultats locaux du TP8

| Indicateur | Résultat |
|---|---:|
| Tests réussis | 197 |
| Tests d'intégration API | 21 |
| Tests de l'assistant | 9 |
| Couverture globale | 95,55 % |
| Seuil minimal exigé | 80 % |
| Couverture API | 99 % |
| Couverture assistant | 99 % |
| Couverture DTO | 100 % |
| Couverture ServiceCatalogue | 100 % |
| Couverture ServiceCommande | 100 % |
| Vérification Ruff | Réussie |
| Formatage Ruff | 70 fichiers conformes |

Les vérifications automatiques utilisent GitHub Actions et SonarQube Cloud.

- [GitHub Actions](https://github.com/kayz-ox/soukconnect/actions)
- [SonarQube Cloud](https://sonarcloud.io/dashboard?id=kayz-ox_soukconnect)

### Historique de la qualité

| TP | Tests réussis | Couverture globale |
|---|---:|---:|
| TP6 | 152 | 93,26 % |
| TP7 | 164 | 93,64 % |
| TP8 | 197 | 95,55 % |

La Quality Gate du TP6 a été validée avec une couverture
du nouveau code de 95,35 %.

![Tableau de bord SonarQube du TP6](docs/sonarqube_tp6.png)

### Analyse SonarQube Cloud du TP8

La pull request #10 a validé les trois contrôles obligatoires
de la branche principale.

| Indicateur | Résultat |
|---|---:|
| Quality Gate | Passed |
| Couverture du nouveau code | 97,77 % |
| Nouvelles anomalies | 0 |
| Anomalies acceptées | 0 |
| Duplications | 0,0 % |
| Security Hotspots | 0 |
| GitHub Actions Python 3.12 | Réussi |
| GitHub Actions Python 3.15 | Réussi |

[Pull request du TP8](https://github.com/kayz-ox/soukconnect/pull/10)

![Tableau de bord SonarQube du TP8](docs/sonarqube_tp8.png)


## Limites connues

- Les données sont conservées en mémoire et réinitialisées au redémarrage.
- L'authentification réelle reste à implémenter.
- L'en-tête facultatif X-Client-Email simule un contrôle d'identité.
- Les routes du back-office ne disposent pas encore de contrôle des rôles.
- Les paiements utilisent une passerelle simulée.
- Les réservations de stock concurrentes ne sont pas protégées par des transactions.
- L'assistant dépend de la qualité et de la couverture des documents FAQ.
- Les favoris sont disponibles dans le domaine métier sans route REST dédiée.

## Structure du dépôt

```text
soukconnect/   Domaine métier, services, API et assistant
tests/         Tests unitaires et tests d'intégration
web/           Interface HTML, CSS et JavaScript
donnees/       Documents FAQ et jeu d'évaluation
mesures/       Mesures de performances et évaluation de l'assistant
docs/          Conception, rapports, sprint et captures
.github/       Workflows CI et modèle de pull request
IA.md          Journal d'utilisation de l'intelligence artificielle
```

## Avancement du module

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests, TDD et qualité du code
- [x] TP7 · Travail collaboratif
- [x] TP8 · API REST, interface web et assistant IA

## Utilisation de l'intelligence artificielle

Les usages de l'intelligence artificielle sont documentés dans
le [journal IA](IA.md).
