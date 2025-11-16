# calculator.py

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error" # As per spec FR-008
    return x / y

def main():
    print("Simple CLI Calculator")
    print("Enter 'exit' to quit")

    while True:
        try:
            num1_input = input("Enter first number: ")
            if num1_input.lower() == 'exit':
                break
            num1 = float(num1_input)

            operator = input("Enter operator (+, -, *, /): ")
            if operator.lower() == 'exit':
                break

            num2_input = input("Enter second number: ")
            if num2_input.lower() == 'exit':
                break
            num2 = float(num2_input)

            result = None
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            else:
                print("Invalid operator. Please use +, -, *, or /.")
                continue

            print(f"Result: {result}")

        except ValueError:
            print("Invalid number input. Please enter numeric values.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
