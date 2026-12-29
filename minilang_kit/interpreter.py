"""Interpreter for MiniLang (Task 4).

scope is 'static' or 'dynamic'. It only matters when a function is called:
the body runs in the environment of the definition (static) or of the call
(dynamic).

The type checker assumes static scoping. Under dynamic scoping a function may
see a rebinding of a different type, so operand types are checked here too.
"""
from .ast_nodes import Node, Num, Bool, Var, BinOp, Not, Let, If, FunDef, Call
from .errors import RuntimeErrorML


class Closure:
    """A function value: parameter, body and the environment at its definition."""
    def __init__(self, param, body, env):
        self.param, self.body, self.env = param, body, env


KIND_NAMES = {int: "int", bool: "bool", Closure: "function"}


def require(value, kind, where):
    """Return value if it is of the given kind, otherwise a run-time error."""
    if type(value) is not kind:         # not isinstance: True is an int in Python
        raise RuntimeErrorML(f"{where} must be {KIND_NAMES[kind]}, "
                             f"but got {KIND_NAMES[type(value)]}")
    return value


def divide(a, b):
    """Integer division, rounding toward zero."""
    if b == 0:
        raise RuntimeErrorML("division by zero")
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def apply_op(op, a, b):
    kind = bool if op in ("and", "or", "xor") else int
    require(a, kind, f"left side of {op}")
    require(b, kind, f"right side of {op}")
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return divide(a, b)
    if op == "%":
        if b == 0:
            raise RuntimeErrorML("modulo by zero")
        return a - b * divide(a, b)
    if op == "^":
        if b < 0:
            raise RuntimeErrorML("negative exponent")
        return a ** b
    if op == "<":
        return a < b
    if op == "==":
        return a == b
    if op == "and":
        return a and b
    if op == "or":
        return a or b
    if op == "xor":
        return a != b
    raise RuntimeErrorML(f"unknown operator {op}")


def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, (Num, Bool)):
        return node.value

    if isinstance(node, Var):
        return env[node.name]

    if isinstance(node, BinOp):
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)
        return apply_op(node.op, left, right)

    if isinstance(node, Not):
        return not require(evaluate(node.expr, env, scope), bool, "operand of not")

    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: value}, scope)

    if isinstance(node, If):
        if require(evaluate(node.cond, env, scope), bool, "condition of if"):
            return evaluate(node.then_branch, env, scope)
        return evaluate(node.else_branch, env, scope)

    if isinstance(node, FunDef):
        closure = Closure(node.param, node.body, env)
        return evaluate(node.rest, {**env, node.name: closure}, scope)

    if isinstance(node, Call):
        fun = require(env[node.name], Closure, node.name)
        arg = require(evaluate(node.arg, env, scope), int, f"argument of {node.name}")
        base = fun.env if scope == "static" else env
        try:
            result = evaluate(fun.body, {**base, fun.param: arg}, scope)
        except RecursionError:
            # Only expected under dynamic scoping, where a body can see itself.
            raise RuntimeErrorML("function calls nested too deeply") from None
        return require(result, int, f"result of {node.name}")

    raise RuntimeErrorML(f"cannot evaluate {type(node).__name__}")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
