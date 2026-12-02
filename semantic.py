
"""
MiniLang - Semantic Analyzer
Checks variable declarations and usage.
"""

from lexer import tokenize, LexerError
from parser import (
    Parser,
    ParserError,
    ProgramNode,
    DeclarationNode,
    AssignmentNode,
    PrintNode,
    BinaryOperationNode,
    NumberNode,
    VariableNode
)


# ==========================================
# 1. SEMANTIC ERROR
# ==========================================

class SemanticError(Exception):
    pass


# ==========================================
# 2. SEMANTIC ANALYZER
# ==========================================

class SemanticAnalyzer:

    def __init__(self):
        self.symbol_table = {}

    def analyze(self, node):

        if isinstance(node, ProgramNode):

            for statement in node.statements:
                self.analyze(statement)

        elif isinstance(node, DeclarationNode):

            name = node.name

            # Check duplicate declaration
            if name in self.symbol_table:
                raise SemanticError(
                    f"Variable '{name}' is already declared."
                )

            # Check expression before declaring variable
            self.check_expression(node.expression)

            self.symbol_table[name] = "declared"

        elif isinstance(node, AssignmentNode):

            name = node.name

            # Check whether variable is declared
            if name not in self.symbol_table:
                raise SemanticError(
                    f"Variable '{name}' is not declared."
                )

            self.check_expression(node.expression)

        elif isinstance(node, PrintNode):

            self.check_expression(node.expression)

    # ======================================
    # 3. CHECK EXPRESSIONS
    # ======================================

    def check_expression(self, node):

        if isinstance(node, NumberNode):
            return

        elif isinstance(node, VariableNode):

            if node.name not in self.symbol_table:
                raise SemanticError(
                    f"Variable '{node.name}' is not declared."
                )

        elif isinstance(node, BinaryOperationNode):

            self.check_expression(node.left)
            self.check_expression(node.right)

        else:
            raise SemanticError("Invalid expression.")

    # ======================================
    # 4. DISPLAY SYMBOL TABLE
    # ======================================

    def display_symbol_table(self):

        print("\nSYMBOL TABLE")
        print("=" * 35)

        if not self.symbol_table:
            print("No variables declared.")
        else:
            for name, status in self.symbol_table.items():
                print(f"{name:<15} {status}")


# ==========================================
# 5. TEST THE SEMANTIC ANALYZER
# ==========================================

if __name__ == "__main__":

    sample_code = """
    let a = 10;
    let b = 20;
    let sum = a + b;
    print(sum);
    """

    print("\nMINILANG SEMANTIC ANALYZER")
    print("=" * 45)

    try:

        tokens = tokenize(sample_code)

        parser = Parser(tokens)

        ast = parser.parse()

        analyzer = SemanticAnalyzer()

        analyzer.analyze(ast)

        print("\nSemantic Analysis Completed Successfully!")

        analyzer.display_symbol_table()

    except (LexerError, ParserError, SemanticError) as error:

        print("\nCompilation Error:", error)
