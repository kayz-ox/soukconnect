from soukconnect.evenements import Evenements
from soukconnect.outils import mots_normalises, sans_accents


def test_sans_accents():
    assert sans_accents("Théière") == "Theiere"


def test_mots_normalises():
    assert mots_normalises("L'Huile d'Argan") == ["l", "huile", "d", "argan"]


def test_publication_evenement():
    bus = Evenements()
    messages = []
    bus.abonner("stock", messages.append)
    bus.publier("stock", 5)
    assert messages == [5]


def test_evenement_sans_abonne():
    bus = Evenements()
    messages = []
    bus.abonner("stock", messages.append)
    bus.publier("commande", 10)
    assert messages == []
