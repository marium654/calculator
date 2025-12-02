# API Contract: Calculator Expression Evaluator (Library)

This feature will expose a single function within a Python module, designed to evaluate mathematical expressions.

## Function: `evaluate_expression`

### Description
Evaluates a given mathematical expression string and returns the numeric result.

### Signature
```python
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
    pass
```

### Parameters
- `expression` (string): The mathematical expression to be evaluated.

### Returns
- `float` or `int`: The result of the evaluation.

### Raises
- `ValueError`: For invalid expressions, including:
    - Syntax errors (e.g., "1 + * 2")
    - Division by zero (e.g., "10 / 0")
    - Unsupported operations or syntax (e.g., containing parentheses)
