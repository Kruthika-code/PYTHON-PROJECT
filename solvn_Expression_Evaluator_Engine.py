Expected Output:

=== Expression Evaluator Engine ===
Supported: +, -, *, /, ^, and ( )
Type an expression to evaluate, or 'exit' to quit.

Expr > 3 + 4 * (2 - 1)
Postfix (RPN): 3 4 2 1 - * +
Result       : 7

Expr > 2 ^ 3 ^ 2
Postfix (RPN): 2 3 2 ^ ^
Result       : 512

Expr > 10 / 0
Error: Cannot divide by zero.

Expr > (5 + 3) * 2.5
Postfix (RPN): 5 3 + 2.5 *
Result       : 20

Expr > exit
Exiting Expression Evaluator Engine. Goodbye!
