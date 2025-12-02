from calculator import evaluate_expression
 
# Example usage:
try:
    expression = "10 + 5 * 2 - 1"
    result = evaluate_expression(expression)
    print(f"The result of '{expression}' is: {result}")       
     
    expression_div_zero = "10 / 0"
    result_div_zero = evaluate_expression(expression_div_zero)
    print(f"The result of '{expression_div_zero}' is: {result_div_zero}")
except ValueError as e:
        print(f"Error: {e}")
    
try:
    expression_invalid = "10 + * 5"
    result_invalid = evaluate_expression(expression_invalid)
    print(f"The result of '{expression_invalid}' is: {result_invalid}")
except ValueError as e:
        print(f"Error: {e}")