"""Conservative Python AST checks; findings are not proofs of defects."""
import ast
from dataclasses import dataclass

@dataclass(frozen=True)
class Finding:
    rule: str
    line: int
    column: int
    message: str

def detect(source: str) -> list[Finding]:
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [Finding("E001", exc.lineno or 0, max(0, (exc.offset or 1)-1), str(exc))]
    findings = []
    def add(node, rule, message):
        findings.append(Finding(rule, node.lineno, node.col_offset, message))
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            add(node, "E002", "Bare except catches BaseException")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"eval", "exec"}:
            add(node, "E003", "Review dynamic code execution; name resolution not checked")
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for default in [*node.args.defaults, *node.args.kw_defaults]:
                if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                    add(default, "E004", "Mutable default argument")
        if isinstance(node, ast.Compare) and any(isinstance(op, (ast.Is, ast.IsNot)) for op in node.ops):
            if any(isinstance(v, ast.Constant) and type(v.value) in (int, float, str, bytes) for v in [node.left, *node.comparators]):
                add(node, "E005", "Review identity comparison with literal")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)) and isinstance(node.right, ast.Constant) and type(node.right.value) in (int, float, complex) and node.right.value == 0:
            add(node, "E006", "Literal zero divisor")
    return sorted(findings, key=lambda f: (f.line, f.column, f.rule))
