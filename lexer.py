
"""
MiniLang - Lexical Analyzer
Converts source code into tokens.
"""

from dataclasses import dataclass

# Keywords supported by MiniLang
KEYWORDS = {"let", "print"}

# Operators
OPERATORS = {"+", "-", "*", "/", "=", "<", ">", "==", "!=", "<=", ">="}

# Special symbols
SYMBOLS = {"(", ")", ";"}


@dataclass
class Token:
    type: str
    value: str
    line: int
    column: int

    def __str__(self):
        return f"{self.type:<12} {self.value:<10} Line: {self.line}"


class LexerError(Exception):
    pass


def tokenize(source_code):

    tokens = []
    i = 0
    line = 1
    column = 1

    while i < len(source_code):

        char = source_code[i]

        # Ignore spaces and tabs
        if char in " \t\r":
            i += 1
            column += 1
            continue

        # Handle new lines
        if char == "\n":
            i += 1
            line += 1
            column = 1
            continue

        # Handle comments
        if source_code.startswith("//", i):
            while i < len(source_code) and source_code[i] != "\n":
                i += 1
                column += 1
            continue

        start_line = line
        start_column = column

        # Identify keywords and identifiers
        if char.isalpha() or char == "_":

            start = i

            while i < len(source_code) and (
                source_code[i].isalnum() or source_code[i] == "_"
            ):
                i += 1
                column += 1

            value = source_code[start:i]

            if value in KEYWORDS:
                token_type = "KEYWORD"
            else:
                token_type = "IDENTIFIER"

            tokens.append(
                Token(token_type, value, start_line, start_column)
            )
            continue

        # Identify numbers
        if char.isdigit():

            start = i
            dot_count = 0

            while i < len(source_code):

                if source_code[i].isdigit():
                    i += 1
                    column += 1

                elif source_code[i] == ".":
                    dot_count += 1

                    if dot_count > 1:
                        raise LexerError(
                            f"Invalid number at line {line}"
                        )

                    i += 1
                    column += 1

                else:
                    break

            value = source_code[start:i]

            if value.endswith("."):
                raise LexerError(
                    f"Invalid number at line {start_line}"
                )

            tokens.append(
                Token("NUMBER", value, start_line, start_column)
            )
            continue

        # Identify operators (check two-character operators first)
        two_char = source_code[i:i + 2]

        if two_char in OPERATORS:
            tokens.append(
                Token("OPERATOR", two_char, start_line, start_column)
            )
            i += 2
            column += 2
            continue

        if char in OPERATORS:
            tokens.append(
                Token("OPERATOR", char, start_line, start_column)
            )
            i += 1
            column += 1
            continue

        # Identify special symbols
        if char in SYMBOLS:
            tokens.append(
                Token("SYMBOL", char, start_line, start_column)
            )
            i += 1
            column += 1
            continue

        # Invalid character
        raise LexerError(
            f"Unexpected character '{char}' "
            f"at line {line}, column {column}"
        )

    tokens.append(Token("EOF", "", line, column))

    return tokens


# Test the lexer
if __name__ == "__main__":

    sample_code = """
let a = 10;
let b = 20;
let sum = a + b;
print(sum);
"""

    try:
        print("\nMINILANG LEXICAL ANALYZER")
        print("=" * 45)

        result = tokenize(sample_code)

        for token in result:
            print(token)

        print("\nLexical Analysis Completed Successfully!")

    except LexerError as error:
        print("Lexical Error:", error)
