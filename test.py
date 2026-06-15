from evaluator import evaluate_code

result = evaluate_code(
    "Write a function to add two numbers",
    """
def add(a,b):
    return a+b
"""
)

print(result)