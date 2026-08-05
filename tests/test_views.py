"""API publique des classes spatiales (``bim_query.views``)."""

from __future__ import annotations

from pathlib import Path

import bim_query
from bim_query import views


def test_spatial_classes_is_public_and_frozen():
    """``SPATIAL_CLASSES`` est exportée par le paquet, et non modifiable.

    Un consommateur qui compose sa propre sélection a besoin de distinguer un
    composant de son conteneur. Tant que la liste n'était que privée, il fallait
    l'atteindre par un nom souligné — ce qu'un dépôt client faisait déjà via une
    façade. Une constante partagée et mutable serait par ailleurs un piège :
    l'altérer chez un appelant changerait le filtrage de tous les autres dans le
    même processus.
    """
    assert bim_query.SPATIAL_CLASSES is views.SPATIAL_CLASSES
    assert "SPATIAL_CLASSES" in bim_query.__all__
    assert isinstance(views.SPATIAL_CLASSES, frozenset)
    assert views.SPATIAL_CLASSES == {
        "IfcSite",
        "IfcBuilding",
        "IfcBuildingStorey",
        "IfcSpace",
        "IfcZone",
    }


def test_the_private_name_remains_an_alias_of_the_public_one():
    """Compat : le nom privé a fuité hors du paquet, il ne peut pas disparaître ici.

    Il est importé par du code de production d'``audit-bim-i3f`` à travers une
    façade. Le retirer dans la même version que la promotion casserait un
    consommateur réel sans que rien ne l'annonce — la migration et la
    suppression sont deux lots, dans cet ordre.
    """
    assert views._SPATIAL_CLASSES is views.SPATIAL_CLASSES


def test_filtering_still_consults_the_public_constant():
    """Non-vacuité : la constante publique doit rester celle que le code lit.

    Sans ce contrôle, on pourrait exposer une constante correcte que plus aucun
    code n'utiliserait — une API publique sans effet.
    """
    source = Path(views.__file__).read_text(encoding="utf-8")
    assert source.count("in SPATIAL_CLASSES") >= 2
