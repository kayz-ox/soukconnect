# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Auteur

| Nom | Compte GitHub | Rôle au TP1 |
|---|---|---|
| AIT ARKONTE Mohamed | @kayz-ox | pilote |

Le projet est réalisé individuellement. L'auteur assure le développement, les tests et la documentation.

## Installer le projet

```bash
git clone https://github.com/kayz-ox/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows (PowerShell) : .venv\Scripts\Activate.ps1
# Linux / macOS        : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## TP6 - Tests et qualité du code

- 152 tests réussis
- Couverture globale : 93,26 %
- Couverture du nouveau code : 95,35 %
- Quality Gate : Passed

![Tableau de bord SonarQube](docs/sonarqube_tp6.png)

## Fonctionnalités

- US-34 · Liste de favoris (50 produits au plus)
- US-33 · Recherche par mots-clés, sans accents ni majuscules
