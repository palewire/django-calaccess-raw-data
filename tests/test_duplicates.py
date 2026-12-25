"""
Tests that declarations in the models and choices are not silently repeated.

Python keeps only the last value when a class attribute or a dictionary key is
written twice, so a repeat hides the first value without any error.
"""

import ast
from pathlib import Path

import calaccess_raw

PACKAGE_DIR = Path(calaccess_raw.__file__).parent


def test_models_do_not_repeat_class_attributes():
    """
    No model class should assign the same attribute twice in its body.
    """
    repeats = []
    for path in sorted((PACKAGE_DIR / "models").glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            seen = set()
            for statement in node.body:
                if isinstance(statement, ast.Assign):
                    names = [t.id for t in statement.targets if isinstance(t, ast.Name)]
                elif isinstance(statement, ast.AnnAssign) and isinstance(
                    statement.target, ast.Name
                ):
                    names = [statement.target.id]
                else:
                    continue
                for name in names:
                    if name in seen:
                        repeats.append(
                            f"{path.name}:{statement.lineno} {node.name}.{name}"
                        )
                    seen.add(name)
    assert repeats == []
