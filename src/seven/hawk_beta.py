"""Bounded exact rational arithmetic, without eval or exec."""
import ast
import operator
from fractions import Fraction

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
MAX_BITS = 4096

def calculate(expression: str) -> Fraction:
    if len(expression) > 4096:
        raise ValueError("Expression too long")
    tree = ast.parse(expression, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 256:
        raise ValueError("Expression too complex")
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            result = Fraction(node.value)
        elif isinstance(node, ast.UnaryOp) and type(node.op) in (ast.UAdd, ast.USub):
            value = visit(node.operand)
            result = -value if isinstance(node.op, ast.USub) else value
        elif isinstance(node, ast.BinOp) and type(node.op) in OPS:
            result = OPS[type(node.op)](visit(node.left), visit(node.right))
        else:
            raise ValueError("Unsupported expression")
        if max(result.numerator.bit_length(), result.denominator.bit_length()) > MAX_BITS:
            raise ValueError("Arithmetic size limit exceeded")
        return result
    return visit(tree.body)
