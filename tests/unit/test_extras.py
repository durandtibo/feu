from __future__ import annotations

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parents[2] / "pyproject.toml"


############################
#     Tests for extras     #
############################


def test_all_extra_is_listed_for_the_build_hook() -> None:
    # uv reads the extras of a source distribution from pyproject.toml, so
    # `all` must be listed there; the build hook generates its dependencies.
    extras = tomllib.loads(PYPROJECT.read_text())["project"]["optional-dependencies"]
    assert extras.get("all") == []
