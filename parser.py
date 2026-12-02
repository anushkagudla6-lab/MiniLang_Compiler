
"""
MiniLang - Syntax Analyzer
Checks program grammar and generates an Abstract Syntax Tree.
"""

from dataclasses import dataclass
from lexer import tokenize, LexerError


# ==========================================
# 1. AST NODE CLASSES
# ==========================================

@dataclass
class NumberNode:
    value: object


@dataclass
class VariableNode:
    name: str


@dataclass
class BinaryOperationNode:
    left: object
    operator: str
    right: object


@dataclass
class DeclarationNode:
    name: str
    expression: object


@dataclass
class AssignmentNode:
    name: str
    expression: object


@dataclass
class PrintNode:
    expression: object


@dataclass
class ProgramNode:
    statements: list


# ==========================================
# 2. PARSER ERROR
# ==========================================

class ParserError(Exception):
    pass


# ==========================================
# 3. PARSER CLASS
# ==========================================

class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        return self.tokens[self.position]

    def advance(self):
        self.position += 1

    def expect(self, token_type, value=None):

        token = self.current_token()

        if token.type != token_type:
            raise ParserError(
                f"Expected {token_type}, but found "
                f"'{token.value}' at line {token.line}"
            )

        if value is not None and token.value != value:
            raise ParserError(
                f"Expected '{value}', but found "
                f"'{token.value}' at line {token.line}"
            )

        self.advance()
        return token

    # Parse complete program
    def parse(self):

        statements = []

        while self.current_token().type != "EOF":
            statements.append(self.parse_statement())

        return ProgramNode(statements)

    # Parse statements
    def parse_statement(self):

        token = self.current_token()

        # Variable declaration
        if token.type == "KEYWORD" and token.value == "let":

            self.advance()

            name = self.expect("IDENTIFIER").value

            self.expect("OPERATOR", "=")

            expression = self.parse_expression()

            self.expect("SYMBOL", ";")

            return DeclarationNode(name, expression)

        # Print statement
        elif token.type == "KEYWORD" and token.value == "print":

            self.advance()

            self.expect("SYMBOL", "(")

            expression = self.parse_expression()

            self.expect("SYMBOL", ")")
            self.expect("SYMBOL", ";")

            return PrintNode(expression)

        # Assignment statement
        elif token.type == "IDENTIFIER":

            name = token.value
            self.advance()

            self.expect("OPERATOR", "=")

            expression = self.parse_expression()

            self.expect("SYMBOL", ";")

            return AssignmentNode(name, expression)

        else:

            raise ParserError(
                f"Invalid statement '{token.value}' "
                f"at line {token.line}"
            )

    # Addition and subtraction
    def parse_expression(self):

        node = self.parse_term()

        while (
            self.current_token().type == "OPERATOR"
            and self.current_token().value in ("+", "-")
        ):

            operator = self.current_token().value
            self.advance()

            right = self.parse_term()

            node = BinaryOperationNode(
                node, operator, right
            )

        return node

    # Multiplication and division
    def parse_term(self):

        node = self.parse_factor()

        while (
            self.current_token().type == "OPERATOR"
            and self.current_token().value in ("*", "/")
        ):

            operator = self.current_token().value
            self.advance()

            right = self.parse_factor()

            node = BinaryOperationNode(
                node, operator, right
            )

        return node

    # Numbers, variables and parentheses
    def parse_factor(self):

        token = self.current_token()

        if token.type == "NUMBER":

            self.advance()

            if "." in token.value:
                return NumberNode(float(token.value))

            return NumberNode(int(token.value))

        elif token.type == "IDENTIFIER":

            self.advance()
            return VariableNode(token.value)

        elif token.type == "SYMBOL" and token.value == "(":

            self.advance()

            node = self.parse_expression()

            self.expect("SYMBOL", ")")

            return node

        else:

            raise ParserError(
                f"Unexpected token '{token.value}' "
                f"at line {token.line}"
            )


# ==========================================
# 4. DISPLAY ABSTRACT SYNTAX TREE
# ==========================================

def display_ast(node, level=0):

    indent = "  " * level

    if isinstance(node, ProgramNode):

        print(indent + "Program")

        for statement in node.statements:
            display_ast(statement, level + 1)

    elif isinstance(node, DeclarationNode):

        print(indent + f"Declaration: {node.name}")
        display_ast(node.expression, level + 1)

    elif isinstance(node, AssignmentNode):

        print(indent + f"Assignment: {node.name}")
        display_ast(node.expression, level + 1)

    elif isinstance(node, PrintNode):

        print(indent + "Print")
        display_ast(node.expression, level + 1)

    elif isinstance(node, BinaryOperationNode):

        print(indent + f"Operator: {node.operator}")
        display_ast(node.left, level + 1)
        display_ast(node.right, level + 1)

    elif isinstance(node, NumberNode):

        print(indent + f"Number: {node.value}")

    elif isinstance(node, VariableNode):

        print(indent + f"Variable: {node.name}")


# ==========================================
# 5. TEST THE PARSER
# ==========================================

if __name__ == "__main__":

    sample_code = """
    let a = 10;
    let b = 20;
    let sum = a + b * 2;
    print(sum);
    """

    try:
        tokens = tokenize(sample_code)

        parser = Parser(tokens)

        ast = parser.parse()

        print("\nMINILANG SYNTAX ANALYZER")
        print("=" * 45)

        print("\nSyntax Analysis Completed Successfully!")

        print("\nABSTRACT SYNTAX TREE")
        print("=" * 45)

        display_ast(ast)

    except (LexerError, ParserError) as error:
        print("\nCompilation Error:", error)