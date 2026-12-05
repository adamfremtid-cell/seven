"""Straight-line assignment dependency analysis; not a full Python DFG."""
import ast
from dataclasses import dataclass

@dataclass(frozen=True)
class Node:
    target: str
    version: int
    line: int
    dependencies: tuple[str, ...]

@dataclass(frozen=True)
class Graph:
    nodes: tuple[Node, ...]
    unresolved_inputs: tuple[str, ...]

def analyze(source: str) -> Graph:
    tree = ast.parse(source)
    versions = {}
    nodes = []
    unresolved = set()
    for stmt in tree.body:
        if not isinstance(stmt, ast.Assign) or len(stmt.targets) != 1 or not isinstance(stmt.targets[0], ast.Name):
            raise ValueError("Only simple top-level assignments are supported")
        for expr in ast.walk(stmt.value):
            if not isinstance(expr, (ast.Name, ast.Load, ast.Constant, ast.BinOp, ast.UnaryOp, ast.operator, ast.unaryop)):
                raise ValueError("Unsupported expression")
        deps = set()
        for expr in ast.walk(stmt.value):
            if isinstance(expr, ast.Name):
                if expr.id not in versions:
                    unresolved.add(expr.id)
                deps.add(f"{expr.id}@{versions.get(expr.id, 0)}")
        name = stmt.targets[0].id
        versions[name] = versions.get(name, 0) + 1
        nodes.append(Node(name, versions[name], stmt.lineno, tuple(sorted(deps))))
    return Graph(tuple(nodes), tuple(sorted(unresolved)))
