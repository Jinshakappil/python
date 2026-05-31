def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y

def main():
    """Main application loop for the calculator."""
    print("--- Simple Python Calculator ---")
    print("Available operations: +, -, *, /")
    print("Type 'exit' at any prompt to quit.")

    while True:
        try:
            # Input for the first number
            raw_num1 = input("\nEnter first number: ").strip().lower()
            if raw_num1 == 'exit':
                break
            num1 = float(raw_num1)

            # Input for the operator
            op = input("Enter operator (+, -, *, /): ").strip()
            if op == 'exit':
                break
            if op not in ['+', '-', '*', '/']:
                print("Invalid operator. Please use one of: +, -, *, /")
                continue

            # Input for the second number
            raw_num2 = input("Enter second number: ").strip().lower()
            if raw_num2 == 'exit':
                break
            num2 = float(raw_num2)

            # Calculation logic
            if op == '+':
                result = add(num1, num2)
            elif op == '-':
                result = subtract(num1, num2)
            elif op == '*':
                result = multiply(num1, num2)
            elif op == '/':
                result = divide(num1, num2)

            # Formatting result: display as int if there's no decimal remainder
            display_result = int(result) if result.is_integer() else result
            print(f"Result: {display_result}")

        except ValueError:
            print("Error: Invalid input. Please enter numeric values.")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

    print("Calculator closed. Goodbye!")

if __name__ == "__main__":
    main()