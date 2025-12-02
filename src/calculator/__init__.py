import re

def evaluate_expression(expression: str) -> float | int:
    """
    Evaluates a mathematical expression string.

    Args:
        expression (str): The mathematical expression to evaluate (e.g., "1 + 2 * 3").
                          Only supports addition, subtraction, multiplication, and division.
                          Whitespace is ignored. Parentheses are not supported.

    Returns:
        float | int: The numeric result of the evaluation.

    Raises:
        ValueError: If the expression is invalid (e.g., syntax error, division by zero).
    """
    expression = expression.replace(" ", "")
    if not re.match(r'^[\d\.\+\-\*\/]+$', expression):
        raise ValueError("Invalid characters in expression")

    tokens = re.split(r'([\+\-\*\/])', expression)
    if not tokens[0]:
        tokens.pop(0) # handle leading operator

    # Multiplication and Division
    i = 0
    while i < len(tokens):
        if tokens[i] == '*':
            if i - 1 < 0 or i + 1 >= len(tokens):
                raise ValueError("Invalid expression")
            result = float(tokens[i-1]) * float(tokens[i+1])
            tokens[i-1:i+2] = [str(result)]
            i = 0
        elif tokens[i] == '/':
            if i - 1 < 0 or i + 1 >= len(tokens):
                raise ValueError("Invalid expression")
            if float(tokens[i+1]) == 0:
                raise ValueError("Division by zero")
            result = float(tokens[i-1]) / float(tokens[i+1])
            tokens[i-1:i+2] = [str(result)]
            i = 0
        else:
            i += 1
    
    # Addition and Subtraction
    result = float(tokens[0])
    i = 1
    while i < len(tokens):
        if tokens[i] == '+':
            result += float(tokens[i+1])
        elif tokens[i] == '-':
            result -= float(tokens[i+1])
        i += 2

    if result.is_integer():
        return int(result)
    return result
