from soukconnect.recherche import IndexTexte


def test_reindexation_apres_renommage(huile):
    index = IndexTexte()
    index.indexer(huile)

    huile.nom = "Huile d'olive"
    index.indexer(huile)

    assert index.rechercher("argan") == []
    assert index.rechercher("olive") == [huile]
