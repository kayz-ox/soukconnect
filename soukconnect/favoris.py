"""Gestion de la liste de favoris."""

from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(Exception):  # noqa: N818
    """La liste de favoris a atteint sa capacité maximale."""


class ListeFavoris:
    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}

    def ajouter(self, produit: Produit) -> bool:
        if produit in self:
            return False

        if len(self._produits) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine("La liste de favoris est pleine")

        self._produits[produit.sku] = produit
        return True

    def retirer(self, produit: Produit) -> None:
        self._produits.pop(produit.sku, None)

    def produits(self) -> list[Produit]:
        return list(self._produits.values())

    def __contains__(self, produit: Produit) -> bool:
        return produit.sku in self._produits
