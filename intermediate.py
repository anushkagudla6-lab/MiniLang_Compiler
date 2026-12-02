
from lexer import tokenize
from parser import Parser
from semantic import SemanticAnalyzer


class IntermediateCodeGenerator:

    def __init__(self):
        self.code = []
        self.temp_count = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def generate(self, ast):
        self.code = []
        self.temp_count = 0

        for statement in ast.statements:
            self.generate_statement(statement)

        return self.code

    def generate_statement(self, node):

        if node.__class__.__name__ == "DeclarationNode":
            value = self.generate_expression(node.expression)
            self.code.append(f"{node.name} = {value}")

        elif node.__class__.__name__ == "AssignmentNode":
            value = self.generate_expression(node.expression)
            self.code.append(f"{node.name} = {value}")

        elif node.__class__.__name__ == "PrintNode":
            value = self.generate_expression(node.expression)
            self.code.append(f"print {value}")

    def generate_expression(self, node):

        if node.__class__.__name__ == "NumberNode":
            return str(node.value)

        elif node.__class__.__name__ == "VariableNode":
            return node.name

        elif node.__class__.__name__ == "BinaryOperationNode":
            left = self.generate_expression(node.left)
            right = self.generate_expression(node.right)

            temp = self.new_temp()

            self.code.append(
                f"{temp} = {left} {node.operator} {right}"
            )

            return temp

        else:
            raise Exception(
                f"Unsupported expression: {node.__class__.__name__}"
            )


if __name__ == "__main__":

    sample_code = """
    let a = 10;
    let b = 20;
    let sum = a + b * 2;
    print(sum);
    """

    print("MINILANG INTERMEDIATE CODE GENERATOR")
    print("=" * 45)

    try:
        tokens = tokenize(sample_code)
        ast = Parser(tokens).parse()

        analyzer = SemanticAnalyzer()
        analyzer.analyze(ast)

        generator = IntermediateCodeGenerator()
        intermediate_code = generator.generate(ast)

        print("\nIntermediate Code (Three-Address Code)")
        print("=" * 45)

        for instruction in intermediate_code:
            print(instruction)

        print("\nIntermediate Code Generation Completed!")

    except Exception as error:
        print("\nCompilation Error:", error)
