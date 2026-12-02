
import re
from decimal import Decimal, InvalidOperation


class CodeOptimizer:

    def __init__(self):
        self.constants = {}

    def is_number(self, value):
        try:
            Decimal(value)
            return True
        except InvalidOperation:
            return False

    def format_number(self, value):
        if value == value.to_integral_value():
            return str(int(value))

        return format(value.normalize(), "f")

    def replace_constants(self, expression):

        parts = re.split(r"(\b[A-Za-z_]\w*\b)", expression)

        for i, part in enumerate(parts):
            if part in self.constants:
                parts[i] = self.constants[part]

        return "".join(parts)

    def fold_expression(self, expression):

        pattern = (
            r"^\s*(-?\d+(?:\.\d+)?)\s*"
            r"([+\-*/])\s*"
            r"(-?\d+(?:\.\d+)?)\s*$"
        )

        match = re.fullmatch(pattern, expression)

        if not match:
            return expression

        left = Decimal(match.group(1))
        operator = match.group(2)
        right = Decimal(match.group(3))

        try:
            if operator == "+":
                result = left + right

            elif operator == "-":
                result = left - right

            elif operator == "*":
                result = left * right

            elif operator == "/":
                if right == 0:
                    return expression

                result = left / right

            return self.format_number(result)

        except (ArithmeticError, InvalidOperation):
            return expression

    def optimize(self, intermediate_code):

        self.constants = {}
        optimized_code = []

        for instruction in intermediate_code:

            instruction = instruction.strip()

            if instruction.startswith("print "):

                expression = instruction[6:]
                expression = self.replace_constants(expression)

                optimized_code.append("print " + expression)

                continue

            match = re.fullmatch(
                r"([A-Za-z_]\w*)\s*=\s*(.+)",
                instruction
            )

            if not match:
                optimized_code.append(instruction)
                continue

            variable = match.group(1)
            expression = match.group(2).strip()

            # Constant propagation
            expression = self.replace_constants(expression)

            # Constant folding
            expression = self.fold_expression(expression)

            optimized_code.append(
                f"{variable} = {expression}"
            )

            # Update known constant values
            if self.is_number(expression):
                self.constants[variable] = expression

            else:
                self.constants.pop(variable, None)

        return optimized_code


if __name__ == "__main__":

    sample_code = [
        "a = 10",
        "b = 20",
        "t1 = b * 2",
        "t2 = a + t1",
        "sum = t2",
        "print sum"
    ]

    print("MINILANG CODE OPTIMIZER")
    print("=" * 45)

    print("\nOriginal Intermediate Code")
    print("=" * 45)

    for instruction in sample_code:
        print(instruction)

    optimizer = CodeOptimizer()

    optimized_code = optimizer.optimize(sample_code)

    print("\nOptimized Intermediate Code")
    print("=" * 45)

    for instruction in optimized_code:
        print(instruction)

    print("\nCode Optimization Completed!")
