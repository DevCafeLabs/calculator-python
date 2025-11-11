# Simple calculator project (incomplete and buggy)
# TODO: Fix the issues and complete missing features

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    # ⚠️ Bug: No check for division by zero
    return a / b

def power(a, b):
    # ⚠️ Not implemented yet
    pass

def calculate():
    print("Welcome to the buggy calculator!")
    print("Operations: +, -, *, /, ^ (power), or 'q' to quit")
    
    while True:
        op = input("Enter operation: ").strip()
        
        if op == "q":
            print("Goodbye!")
            break
        
        # ⚠️ Missing input validation — can crash if user types letters
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        
        if op == "+":
            result = add(a, b)
        elif op == "-":
            result = subtract(a, b)
        elif op == "*":
            result = multiply(a, b)
        elif op == "/":
            result = divide(a, b)
        elif op == "^":
            result = power(a, b)  # ⚠️ Currently returns None
        else:
            print("Unknown operation")
            continue
        
        print(f"Result: {result}")

if __name__ == "__main__":
    calculate()
