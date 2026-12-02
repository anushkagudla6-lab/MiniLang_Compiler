
import io
from contextlib import redirect_stdout

from lexer import tokenize
from parser import Parser, display_ast
from semantic import SemanticAnalyzer
from intermediate import IntermediateCodeGenerator
from optimizer import CodeOptimizer
from code_generator import CodeGenerator


class MiniLangCompiler:

    def compile_and_run(self, source_code):

        result = {
            "success": False,
            "stage": "Starting",
            "tokens": [],
            "ast": "",
            "symbol_table": {},
            "intermediate_code": [],
            "optimized_code": [],
            "target_code": "",
            "output": "",
            "error": ""
        }

        try:
            # PHASE 1: LEXICAL ANALYSIS
            result["stage"] = "Lexical Analysis"

            tokens = tokenize(source_code)

            result["tokens"] = [
                {
                    "type": token.type,
                    "value": token.value,
                    "line": token.line,
                    "column": token.column
                }
                for token in tokens
            ]

            # PHASE 2: SYNTAX ANALYSIS
            result["stage"] = "Syntax Analysis"

            parser = Parser(tokens)
            ast = parser.parse()

            ast_capture = io.StringIO()

            with redirect_stdout(ast_capture):
                display_ast(ast)

            result["ast"] = ast_capture.getvalue()

            # PHASE 3: SEMANTIC ANALYSIS
            result["stage"] = "Semantic Analysis"

            analyzer = SemanticAnalyzer()
            analyzer.analyze(ast)

            result["symbol_table"] = analyzer.symbol_table.copy()

            # PHASE 4: INTERMEDIATE CODE GENERATION
            result["stage"] = "Intermediate Code Generation"

            generator = IntermediateCodeGenerator()
            intermediate_code = generator.generate(ast)

            result["intermediate_code"] = intermediate_code.copy()

            # PHASE 5: CODE OPTIMIZATION
            result["stage"] = "Code Optimization"

            optimizer = CodeOptimizer()
            optimized_code = optimizer.optimize(intermediate_code)

            result["optimized_code"] = optimized_code.copy()

            # PHASE 6: TARGET CODE GENERATION
            result["stage"] = "Target Code Generation"

            code_generator = CodeGenerator()
            python_code = code_generator.generate(optimized_code)

            result["target_code"] = python_code

            # PHASE 7: CODE EXECUTION
            result["stage"] = "Code Execution"

            output_capture = io.StringIO()

            safe_builtins = {
                "print": print
            }

            with redirect_stdout(output_capture):
                exec(
                    python_code,
                    {"__builtins__": safe_builtins},
                    {}
                )

            result["output"] = output_capture.getvalue()
            result["success"] = True
            result["stage"] = "Completed"

        except Exception as error:

            result["error"] = str(error)
            result["success"] = False

        return result


# ==========================================
# TEST THE COMPLETE COMPILER
# ==========================================

if __name__ == "__main__":

    sample_code = """
let a = 10.5;
let b = 2.5;
let result = a + b;
print(result);
"""

    compiler = MiniLangCompiler()

    result = compiler.compile_and_run(sample_code)

    print("\nMINILANG COMPILER")
    print("=" * 50)

    if result["success"]:

        print("\nCompilation Successful!")

        print("\n1. LEXICAL ANALYSIS")
        for token in result["tokens"]:
            print(token)

        print("\n2. ABSTRACT SYNTAX TREE")
        print(result["ast"])

        print("\n3. SYMBOL TABLE")
        for name, status in result["symbol_table"].items():
            print(f"{name:<15} {status}")

        print("\n4. INTERMEDIATE CODE")
        for line in result["intermediate_code"]:
            print(line)

        print("\n5. OPTIMIZED CODE")
        for line in result["optimized_code"]:
            print(line)

        print("\n6. GENERATED PYTHON CODE")
        print(result["target_code"])

        print("\n7. PROGRAM OUTPUT")
        print(result["output"])

        print("\nCompilation and Execution Completed Successfully!")

    else:

        print("\nCOMPILATION FAILED!")
        print("Failed Stage:", result["stage"])
        print("Error:", result["error"])
