"""Pin the security-relevant parts of ``.pre-commit-hooks.yaml``."""

from pathlib import Path

import yaml
from assertpy import assert_that

HOOKS_FILE = Path(__file__).parent.parent / ".pre-commit-hooks.yaml"

# Matches py-lintro's in-repo manifest (lgtm-hq/py-lintro#3586).
EXPECTED_ENTRIES = {
    "lintro-check": "lintro check",
    "lintro-format": "lintro format",
}


def _load_hooks() -> list[dict[str, object]]:
    hooks: list[dict[str, object]] = yaml.safe_load(
        HOOKS_FILE.read_text(encoding="utf-8"),
    )
    return hooks


def test_manifest_defines_each_hook_once() -> None:
    """A missing, extra or duplicated hook id fails."""
    hook_ids = [hook["id"] for hook in _load_hooks()]

    assert_that(hook_ids).is_equal_to(list(EXPECTED_ENTRIES))


def test_every_hook_runs_its_expected_command() -> None:
    """Each hook installs from Python and runs serially with its own command."""
    for hook in _load_hooks():
        assert_that(hook).contains_key("id", "name", "entry", "language")
        hook_id = str(hook["id"])
        assert_that(hook["entry"]).described_as(hook_id).is_equal_to(
            EXPECTED_ENTRIES[hook_id],
        )
        assert_that(hook["language"]).described_as(hook_id).is_equal_to("python")
        assert_that(hook.get("require_serial")).described_as(hook_id).is_true()


def test_every_hook_ends_its_default_args_with_separator() -> None:
    """pre-commit appends file names after ``args``, so ``--`` must come last."""
    for hook in _load_hooks():
        assert_that(hook.get("args")).described_as(str(hook["id"])).is_equal_to(["--"])
