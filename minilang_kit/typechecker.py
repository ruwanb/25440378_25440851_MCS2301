"""Type checker for MiniLang (Task 3).

Follows the attribute grammar: the parameter `env` is the inherited attribute
(name -> type) and the value returned by type_of is the synthesised attribute.
"""
from .ast_nodes import Node, Num, Bool, Var, BinOp, Not, Let, If, FunDef, Call
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"


def require(node, wanted, env, where):
    actual = type_of(node, env)
    if actual != wanted:
        raise TypeCheckError(f"{where} must be {wanted}, but got {actual}")


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT

    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable {node.name}")
        if env[node.name] == FUN:
            raise TypeCheckError(f"{node.name} is a function, not a value")
        return env[node.name]

    if isinstance(node, BinOp):
        if node.op in ("+", "-", "*", "/", "%", "^"):
            require(node.left, INT, env, f"left side of {node.op}")
            require(node.right, INT, env, f"right side of {node.op}")
            return INT
        if node.op in ("<", "=="):
            require(node.left, INT, env, f"left side of {node.op}")
            require(node.right, INT, env, f"right side of {node.op}")
            return BOOL
        if node.op in ("and", "or", "xor"):
            require(node.left, BOOL, env, f"left side of {node.op}")
            require(node.right, BOOL, env, f"right side of {node.op}")
            return BOOL

    if isinstance(node, Not):
        require(node.expr, BOOL, env, "operand of not")
        return BOOL

    if isinstance(node, Let):
        value_type = type_of(node.value, env)
        return type_of(node.body, {**env, node.name: value_type})

    if isinstance(node, If):
        require(node.cond, BOOL, env, "condition of if")
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError("branches of if must have the same type, "
                                 f"but got {then_type} and {else_type}")
        return then_type

    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function {node.name}")
        if env[node.name] != FUN:
            raise TypeCheckError(f"{node.name} is not a function")
        require(node.arg, INT, env, f"argument of {node.name}")
        return INT

    if isinstance(node, FunDef):
        # The function's own name is not added for its body: no recursion.
        require(node.body, INT, {**env, node.param: INT}, f"body of {node.name}")
        return type_of(node.rest, {**env, node.name: FUN})

    raise TypeCheckError(f"cannot type-check {type(node).__name__}")


def check(node: Node) -> str:
    return type_of(node, {})
