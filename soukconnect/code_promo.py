"""Gestion des codes promotionnels."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", self.code.strip().upper())

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        return arrondir(sous_total * self.pourcentage / 100)
