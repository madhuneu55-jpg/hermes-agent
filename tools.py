from datetime import datetime

def calculator(expression: str):
    try:
        return f"Result: {eval(expression)}"
    except:
        return "Error: Invalid expression"

def get_time():
    now = datetime.now()
    return now.strftime("Current time: %H:%M:%S")