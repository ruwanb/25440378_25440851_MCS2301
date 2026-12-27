"""Recursive-descent parser for MiniLang (Task 2) - TO BE WRITTEN.

The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""
from .ast_nodes import Node, Num, BinOp, Bool, Var, Call, Not, Let, If, FunDef
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        # TODO: implement your grammar, starting from the lowest-precedence
        # level (let / if / fun, then or, and, not, comparison, ...).
        # Let
            if self.match("KEYWORD", "let"):
                if self.match("KEYWORD", "fun"):
                        name = self.expect("IDENT").value
                        self.expect("OP", "(")
                        param = self.expect("IDENT").value
                        self.expect("OP", ")")
                        self.expect("OP", "=")
                        value = self.parse_expr()
                        self.expect("KEYWORD", "in")
                        body = self.parse_expr()
                        return FunDef(name, param, value, body)

                name = self.expect("IDENT").value
                self.expect("OP","=")
                value = self.parse_expr()
                self.expect("KEYWORD", "in")
                body = self.parse_expr()
                return Let(name, value, body)

            # If
            if self.match("KEYWORD", "if"):
                cond = self.parse_expr()
                self.expect("KEYWORD", "then")
                then_branch = self.parse_expr()
                self.expect("KEYWORD", "else")
                else_branch = self.parse_expr()
                return If(cond, then_branch, else_branch)

            # let FunDef
            
            return self.parse_or()          # temporary: will change later

    def parse_add(self) -> Node:
        left = self.parse_mul()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            right    = self.parse_mul()
            left     = BinOp(op, left, right)
        return left

    def parse_mul(self) -> Node:
        left = self.parse_pow()
        while self.check("OP", "*") or self.check("OP", "/") or self.check("OP", "%"):
            op = self.advance().value
            right    = self.parse_pow()
            left     = BinOp(op, left, right)
        return left

    def parse_pow(self) -> Node:
        left = self.parse_atom()
        if self.check("OP", "^"):
            op = self.advance().value
            right = self.parse_pow()          
            return BinOp(op, left, right)
        return left

    def parse_not(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_compare()

    def parse_and(self) -> Node:
        left = self.parse_not()
        while self.check("KEYWORD", "and"):
            op = self.advance().value
            right    = self.parse_not()
            left     = BinOp(op, left, right)
        return left

    def parse_xor(self) -> Node:
            left = self.parse_and()
            while self.check("KEYWORD", "xor"):
                op = self.advance().value
                right    = self.parse_and()
                left     = BinOp(op, left, right)
            return left

    def parse_or(self) -> Node:
            left = self.parse_xor()
            while self.check("KEYWORD", "or"):
                op = self.advance().value
                right    = self.parse_xor()
                left     = BinOp(op, left, right)
            return left 

    def parse_compare(self) -> Node:
        left = self.parse_add()
        if self.check("OP", "<") or self.check("OP", "=="):
            op = self.advance().value
            right = self.parse_add()
            return BinOp(op, left, right)
        return left

    def parse_atom(self) -> Node:
        if self.check("INT"):
            return Num(int(self.advance().value))

        if self.match("KEYWORD", "true"):
            return Bool(True)

        if self.match("KEYWORD", "false"):
            return Bool(False)

        if self.match("OP", "("):
            node = self.parse_expr()
            self.expect("OP", ")")
            return node

        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
                
        
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
