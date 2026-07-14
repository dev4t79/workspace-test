import sys

def run_sequence():
    print(f"Executing using Python version: {sys.version.split()[0]}")
    
    # Prompt the user for input
    user_input = input("Enter your designation: ")
    
    # Evaluate and respond
    if user_input:
        print(f"Status confirmed. Welcome to the environment, {user_input}.")
    else:
        print("Input cannot be blank. Terminating.")

if __name__ == "__main__":
    run_sequence()
