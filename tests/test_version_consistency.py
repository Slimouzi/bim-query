"""`pyproject` et `__init__` doivent annoncer la même version.

Ce paquet **duplique** sa version : elle est écrite en dur dans
``bim_query/__init__.py`` *et* dans ``pyproject.toml``. Toute duplication
finit par diverger, et celle-ci l'a fait — ``__version__`` est resté à
``0.1.4`` pendant que ``pyproject`` passait à ``0.1.6``, deux versions
d'écart, sans qu'aucun test ne le voie.

L'écart ne casse rien tant que personne ne lit ``__version__``. Puis un
consommateur s'en sert pour juger la provenance de ce qu'il reçoit, et la
divergence devient une erreur de diagnostic — la pire espèce, parce qu'elle
répond avec assurance.
"""

from __future__ import annotations

import re
from pathlib import Path

import bim_query


def _pyproject_version() -> str:
    texte = (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', texte, re.M)
    assert match, "prémisse : le pyproject doit déclarer une version"
    return match.group(1)


def test_the_declared_version_matches_the_package_metadata():
    assert bim_query.__version__ == _pyproject_version()


def test_the_guard_reads_a_real_version():
    """Non-vacuité : une lecture qui rendrait la même chose des deux côtés
    par accident — deux chaînes vides, par exemple — ne prouverait rien."""
    version = _pyproject_version()
    assert re.fullmatch(r"\d+\.\d+\.\d+.*", version), version
    assert bim_query.__version__
