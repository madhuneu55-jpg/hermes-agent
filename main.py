from tools import calculator, get_time

def run_agent(user_input):
    user_input = user_input.lower()

    if "time" in user_input:
        return get_time()

    elif any(op in user_input for op in ["+", "-", "*", "/", "**"]):
        return calculator(user_input)

    else:
        return "I can only do calculations or tell time."

if __name__ == "__main__":
    print("Hermes Agent is running...")

    while True:
        user_input = input("Ask me: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        print(run_agent(user_input))
