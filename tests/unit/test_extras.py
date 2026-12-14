from __future__ import annotations

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parents[2] / "pyproject.toml"


############################
#     Tests for extras     #
############################


def test_all_extra_references_the_other_extras() -> None:
    # uv reads the extras of a source distribution from pyproject.toml, so
    # `all` must be listed there, even though the build hook generates it.
    extras = tomllib.loads(PYPROJECT.read_text())["project"]["optional-dependencies"]
    names = ",".join(sorted(name for name in extras if name != "all"))
    assert extras.get("all") == [f"feu[{names}]"]
