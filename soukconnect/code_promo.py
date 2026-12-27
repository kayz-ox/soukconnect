"""Gestion des codes promotionnels."""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        return sous_total * self.pourcentage / 100
