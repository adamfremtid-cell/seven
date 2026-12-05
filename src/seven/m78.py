"""Bounded deterministic rational DAG runtime."""
from dataclasses import dataclass
from fractions import Fraction
from time import perf_counter_ns
from graphlib import TopologicalSorter
from .hawk_beta import calculate

@dataclass(frozen=True)
class Node:
    id: str
    op: str
    deps: tuple[str, ...] = ()
    literal: str | None = None

@dataclass(frozen=True)
class Record:
    id: str
    status: str
    value: str | None
    elapsed_ns: int
    error: str | None = None

def run(nodes: list[Node]) -> tuple[Record, ...]:
    if len(nodes) > 256:
        raise ValueError("Node limit exceeded")
    index = {n.id: n for n in nodes}
    if len(index) != len(nodes):
        raise ValueError("Duplicate node ID")
    for n in nodes:
        if not n.id or any(d not in index for d in n.deps):
            raise ValueError("Invalid node ID or missing dependency")
        if n.op == "literal":
            if n.deps or not isinstance(n.literal, str):
                raise ValueError("Invalid literal node")
        elif n.op not in {"+", "-", "*", "/"} or len(n.deps) != 2 or n.literal is not None:
            raise ValueError("Invalid operator or arity")
    order = tuple(TopologicalSorter({n.id: n.deps for n in nodes}).static_order())
    values = {}
    records = []
    for key in order:
        n = index[key]
        if any(d not in values for d in n.deps):
            records.append(Record(key, "BLOCKED", None, 0, "Dependency failed"))
            continue
        start = perf_counter_ns()
        try:
            if n.op == "literal":
                result = calculate(n.literal)
            else:
                a, b = (values[d] for d in n.deps)
                result = calculate(f"({a}){n.op}({b})")
            values[key] = result
            records.append(Record(key, "EXECUTED", str(result), perf_counter_ns()-start))
        except (ValueError, ArithmeticError, SyntaxError, RecursionError) as exc:
            records.append(Record(key, "ERROR", None, perf_counter_ns()-start, type(exc).__name__))
    return tuple(records)
