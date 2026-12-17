"""
Question (Problem Statement):
Expression Evaluator Engine (Safe Math Parser)
Write a Python program that safely evaluates mathematical expressions
without using eval():
- Support +, -, *, /, ^ (exponent), and parentheses ( ).
- Respect operator precedence (PEMDAS/BODMAS) and support integers/decimals.
- Convert infix expressions to Postfix (RPN) using the Shunting-Yard
  algorithm, then evaluate using a stack.
- Display both the Postfix expression and the final result.
- Handle division by zero and invalid syntax until the user types 'exit'.
"""

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 3,
}

RIGHT_ASSOCIATIVE = {"^"}


def tokenize(expression: str):
    tokens = []
    i = 0
    n = len(expression)

    while i < n:
        ch = expression[i]

        if ch.isspace():
            i += 1
            continue

        if ch.isdigit() or ch == ".":
            num_chars = []
            dot_count = 0
            while i < n and (expression[i].isdigit() or expression[i] == "."):
                if expression[i] == ".":
                    dot_count += 1
                    if dot_count > 1:
                        raise ValueError("Invalid number format.")
                num_chars.append(expression[i])
                i += 1
            tokens.append("".join(num_chars))
            continue

        if ch in PRECEDENCE or ch in ("(", ")"):
            # Handle unary minus (e.g. -5 or 3 * -2 or (-4 + 1))
            if ch == "-" and (not tokens or tokens[-1] in PRECEDENCE or tokens[-1] == "("):
                tokens.append("0")
            tokens.append(ch)
            i += 1
            continue

        raise ValueError(f"Unexpected character: '{ch}'")

    return tokens


def infix_to_postfix(tokens):
    output = []
    op_stack = []

    for token in tokens:
        if token[0].isdigit() or token[0] == ".":
            output.append(token)
        elif token in PRECEDENCE:
            while (
                op_stack
                and op_stack[-1] in PRECEDENCE
                and (
                    (token not in RIGHT_ASSOCIATIVE and PRECEDENCE[op_stack[-1]] >= PRECEDENCE[token])
                    or (token in RIGHT_ASSOCIATIVE and PRECEDENCE[op_stack[-1]] > PRECEDENCE[token])
                )
            ):
                output.append(op_stack.pop())
            op_stack.append(token)
        elif token == "(":
            op_stack.append(token)
        elif token == ")":
            while op_stack and op_stack[-1] != "(":
                output.append(op_stack.pop())
            if not op_stack:
                raise ValueError("Mismatched parentheses.")
            op_stack.pop()

    while op_stack:
        top = op_stack.pop()
        if top in ("(", ")"):
            raise ValueError("Mismatched parentheses.")
        output.append(top)

    return output


def evaluate_postfix(postfix):
    stack = []

    for token in postfix:
        if token in PRECEDENCE:
            if len(stack) < 2:
                raise ValueError("Invalid expression syntax.")
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                if b == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                stack.append(a / b)
            elif token == "^":
                stack.append(a ** b)
        else:
            stack.append(float(token))

    if len(stack) != 1:
        raise ValueError("Invalid expression syntax.")

    return stack[0]


def main():
    print("=== Expression Evaluator Engine ===")
    print("Supported: +, -, *, /, ^, and ( )")
    print("Type an expression to evaluate, or 'exit' to quit.\n")

    while True:
        expr = input("Expr > ").strip()

        if expr.lower() == "exit":
            print("Exiting Expression Evaluator Engine. Goodbye!")
            break

        if not expr:
            continue

        try:
            tokens = tokenize(expr)
            postfix = infix_to_postfix(tokens)
            result = evaluate_postfix(postfix)

            if result.is_integer():
                result = int(result)

            print(f"Postfix (RPN): {' '.join(postfix)}")
            print(f"Result       : {result}\n")
        except (ValueError, ZeroDivisionError) as err:
            print(f"Error: {err}\n")


if __name__ == "__main__":
    main()
