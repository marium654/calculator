from flask import Flask, render_template, request
from calculator import evaluate_expression

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    expression = ''
    if request.method == 'POST':
        expression = request.form['expression']
        try:
            result = evaluate_expression(expression)
        except ValueError as e:
            result = f"Error: {e}"
    return render_template('index.html', expression=expression, result=result)

if __name__ == '__main__':
    app.run(debug=True)
