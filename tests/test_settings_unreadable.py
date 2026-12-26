"""An unreadable rule file is reported by name."""

import pytest

from mcp_codex_allowlist.settings import get_local_exec_rules


def test_non_utf8_rule_file_error_names_the_file(tmp_path):
    rules = tmp_path / ".codex" / "rules"
    rules.mkdir(parents=True)
    bad = rules / "bad.rules"
    bad.write_bytes(b"\xff\xfe\x00bad")

    with pytest.raises(RuntimeError, match="bad.rules"):
        get_local_exec_rules(project_dir=str(tmp_path))
