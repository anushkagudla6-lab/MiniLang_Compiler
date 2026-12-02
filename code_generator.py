
class CodeGenerator:

    def generate(self, intermediate_code):

        target_code = []

        for instruction in intermediate_code:

            instruction = instruction.strip()

            if instruction.startswith("print "):
                expression = instruction[6:]
                target_code.append(f"print({expression})")

            else:
                target_code.append(instruction)

        return "\n".join(target_code)


if __name__ == "__main__":

    sample_intermediate_code = [
        "a = 10",
        "b = 20",
        "t1 = b * 2",
        "t2 = a + t1",
        "sum = t2",
        "print sum"
    ]

    print("MINILANG TARGET CODE GENERATOR")
    print("=" * 45)

    generator = CodeGenerator()

    python_code = generator.generate(sample_intermediate_code)

    print("\nGenerated Python Code")
    print("=" * 45)
    print(python_code)

    print("\nExecuting Generated Python Code")
    print("=" * 45)

    exec(python_code)

    print("\nTarget Code Generation Completed!")
