# Calculator

A simple expression evaluator library.

## Installation

To install the library, you can use pip:

```bash
pip install .
```

To install for development, including tests:

```bash
pip install -e .[dev]
```

## Web UI

To run the web UI for the calculator, follow these steps:

1.  **Install dependencies**:
    ```bash
    pip install -e .[dev]
    ```

2.  **Run the Flask app**:
    ```bash
    flask run
    ```
    
    The application will be available at `http://127.0.0.1:5000`.

## Usage

The library provides a single function, `evaluate_expression`, which takes a string expression and returns the result.

```python
from calculator import evaluate_expression

result = evaluate_expression("2 + 3 * 4")
print(result)  # Output: 14
```

### Supported Operations

- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)

Parentheses are not supported.

### Error Handling

The `evaluate_expression` function will raise a `ValueError` for invalid expressions, such as:
- Division by zero
- Invalid syntax (e.g., `1 + * 2`)

## Running Tests

To run the tests, use `pytest`:

```bash
pytest
```
