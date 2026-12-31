"""NFR-08 layering: import-linter contracts pass and the domain imports only the standard library."""

import ast
import os
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
DOMAIN = BACKEND / "src" / "onboardx" / "domain"
ALLOWED_STDLIB = {"collections", "dataclasses", "datetime", "enum", "re", "typing"}


def test_arch_import_linter_contracts_are_kept():
    lint = Path(sys.executable).with_name("lint-imports")
    # FL-002: put src on the path so the check does not depend on an editable install.
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(filter(None, [str(BACKEND / "src"), os.environ.get("PYTHONPATH")]))}
    result = subprocess.run([str(lint)], cwd=BACKEND, env=env, capture_output=True, text=True, timeout=120)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "0 broken" in result.stdout
    assert "Layered architecture" in result.stdout


def test_arch_domain_imports_only_stdlib_and_domain():
    for path in DOMAIN.glob("*.py"):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            else:
                continue
            for name in names:
                top = name.split(".")[0]
                assert name.startswith("onboardx.domain") or top in ALLOWED_STDLIB, f"{path.name} imports {name}"
