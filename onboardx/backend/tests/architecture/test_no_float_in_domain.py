"""NFR-01: no floating point anywhere in the domain (AST scan)."""

import ast
from pathlib import Path

DOMAIN = Path(__file__).resolve().parents[2] / "src" / "onboardx" / "domain"


def float_uses(source: str) -> list[str]:
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            found.append(f"literal {node.value!r} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id == "float":
            found.append(f"name float at line {node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            found.append(f"true division at line {node.lineno}")
    return found


def test_scanner_detects_floats():
    assert float_uses("x = 0.5")
    assert float_uses("y = float('1')")
    assert float_uses("def f(a: float): pass")
    assert float_uses("z = 7 / 2")
    assert float_uses("z = 7 // 2") == []


def test_arch_domain_has_no_float_literals_calls_annotations_or_true_division():
    files = sorted(DOMAIN.glob("*.py"))
    assert len(files) >= 9
    problems = {p.name: float_uses(p.read_text()) for p in files}
    assert {name: found for name, found in problems.items() if found} == {}
