from __future__ import annotations

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parents[2] / "pyproject.toml"


############################
#     Tests for extras     #
############################


def test_all_extra_is_union_of_the_other_extras() -> None:
    # uv reads the extras of a source distribution from pyproject.toml, so
    # `all` must be declared there and not be added by a build hook.
    extras = tomllib.loads(PYPROJECT.read_text())["project"]["optional-dependencies"]
    others = {dep for name, deps in extras.items() if name != "all" for dep in deps}
    assert extras.get("all") == sorted(others)
