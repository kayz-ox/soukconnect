"""Recherche de produits par mots-clés avec un index inversé."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

MOTS_VIDES = {"de", "la", "le", "les", "du", "des", "un", "une", "d", "l"}


class IndexTexte:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit

        for mot in mots_normalises(produit.nom):
            if mot not in MOTS_VIDES:
                self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        mots = set(mots_normalises(requete)) - MOTS_VIDES

        if not mots:
            return []

        ensembles = [self._index.get(mot, set()) for mot in mots]
        resultats = set.intersection(*ensembles)

        produits = [self._produits[sku] for sku in resultats]
        return sorted(produits, key=lambda p: p.nom)
