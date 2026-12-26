"""Pin the security-relevant defaults in ``.pre-commit-hooks.yaml``."""

from pathlib import Path

import yaml
from assertpy import assert_that

HOOKS_FILE = Path(__file__).parent.parent / ".pre-commit-hooks.yaml"


def test_every_hook_ends_its_default_args_with_separator() -> None:
    """pre-commit appends file names after ``args``, so ``--`` must come last."""
    hooks = yaml.safe_load(HOOKS_FILE.read_text(encoding="utf-8"))

    assert_that([hook["id"] for hook in hooks]).contains(
        "lintro-check",
        "lintro-format",
    )
    for hook in hooks:
        assert_that(hook.get("args")).described_as(hook["id"]).is_equal_to(["--"])
