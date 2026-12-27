"""Gestion des codes promotionnels."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.outils import arrondir
from soukconnect.exceptions import CodePromoInvalide


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", self.code.strip().upper())

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")

        if not re.fullmatch(r"[A-Z0-9]{4,20}", self.code):
            raise ValueError("Code promo invalide")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré")

        return arrondir(sous_total * self.pourcentage / 100)
