"""Recherche de produits par mots-clés avec un index inversé."""

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

MOTS_VIDES = {"de", "la", "le", "les", "du", "des", "un", "une", "d", "l"}


class IndexTexte:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}
        self._mots_par_sku: dict[str, set[str]] = {}

    def indexer(self, produit: Produit) -> None:
        sku = produit.sku
        nouveaux_mots = set(mots_normalises(produit.nom)) - MOTS_VIDES
        anciens_mots = self._mots_par_sku.get(sku, set())

        for mot in anciens_mots - nouveaux_mots:
            self._index[mot].discard(sku)
            if not self._index[mot]:
                del self._index[mot]

        for mot in nouveaux_mots:
            self._index.setdefault(mot, set()).add(sku)

        self._produits[sku] = produit
        self._mots_par_sku[sku] = nouveaux_mots

    def rechercher(self, requete: str) -> list[Produit]:
        mots = set(mots_normalises(requete)) - MOTS_VIDES

        if not mots:
            return []

        ensembles = [self._index.get(mot, set()) for mot in mots]
        resultats = set.intersection(*ensembles)

        produits = [self._produits[sku] for sku in resultats]
        return sorted(produits, key=lambda p: p.nom)
