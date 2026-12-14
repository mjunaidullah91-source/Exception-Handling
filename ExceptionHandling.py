import logging

logging.basicConfig(level=logging.ERROR)

# 1. Basic Calculator with Exception Handling

def calculator():

    print("\n--- Python Calculator ---")

    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            result = num1 / num2

        else:
            raise ValueError("Invalid operator!")

    except ValueError as e:
        print("Input Error:", e)

    except ZeroDivisionError:
        print("Math Error: Cannot divide by zero!")

    else:
        print("Calculation Successful!")
        print("Result:", result)

    finally:
        print("Calculator operation finished.")


# 2. Multiple Exception Handling

def number_converter():

    try:
        value = input("\nEnter a number: ")
        number = int(value)

        print("Converted Number:", number)

    except ValueError:
        print("Error: Please enter a valid integer.")

    except TypeError:
        print("Error: Invalid data type.")

    else:
        print("Number conversion successful!")

    finally:
        print("Conversion process completed.")


# 3. List Exception Handling

def list_example():

    numbers = [10, 20, 30, 40]

    try:
        index = int(input("\nEnter list index (0-3): "))
        print("Selected Number:", numbers[index])

    except ValueError:
        print("Error: Enter an integer index.")

    except IndexError:
        print("Error: List index does not exist.")

    else:
        print("List operation successful!")

    finally:
        print("List operation completed.")


# 4. Dictionary Exception Handling

def dictionary_example():

    information = {
        "name": "Junaid",
        "course": "BSCS",
        "subject": "Python"
    }

    try:
        key = input("\nEnter information key: ")
        print("Value:", information[key])

    except KeyError:
        print("Error: This key does not exist.")

    else:
        print("Dictionary operation successful!")

    finally:
        print("Dictionary operation completed.")


# 5. Custom Exception

class AgeValidationError(Exception):
    pass


def age_check():

    try:
        age = int(input("\nEnter your age: "))

        if age < 18:
            raise AgeValidationError(
                "Age must be 18 or above."
            )

    except ValueError:
        print("Error: Enter a valid age.")

    except AgeValidationError as e:
        print("Custom Error:", e)

    else:
        print("Age accepted!")

    finally:
        print("Age validation completed.")


# 6. Assert Exception Handling

def assert_example():

    try:
        number = int(input("\nEnter a positive number: "))

        assert number > 0, "Number must be positive!"

    except ValueError:
        print("Error: Enter a valid integer.")

    except AssertionError as e:
        print("Assertion Error:", e)

    else:
        print("Positive number accepted!")

    finally:
        print("Assert checking completed.")


# 7. Try and Except with File Handling

def file_example():

    try:
        file = open("student.txt", "r")

        content = file.read()

        print("File Content:")
        print(content)

    except FileNotFoundError:
        print("Error: File does not exist.")

    except PermissionError:
        print("Error: Permission denied.")

    else:
        print("File read successfully!")

    finally:
        try:
            file.close()
            print("File operation completed.")

        except NameError:
            print("File was not opened.")


# 8. Main Program

def main():

    while True:

        print("\n===== EXCEPTION HANDLING SYSTEM =====")
        print("1. Calculator")
        print("2. Number Conversion")
        print("3. List Handling")
        print("4. Dictionary Handling")
        print("5. Age Validation")
        print("6. Assert Handling")
        print("7. File Handling")
        print("8. Exit")

        try:
            choice = int(input("\nSelect an option: "))

            if choice == 1:
                calculator()

            elif choice == 2:
                number_converter()

            elif choice == 3:
                list_example()

            elif choice == 4:
                dictionary_example()

            elif choice == 5:
                age_check()

            elif choice == 6:
                assert_example()

            elif choice == 7:
                file_example()

            elif choice == 8:
                print("Program closed successfully.")
                break

            else:
                raise ValueError("Please select between 1 and 8.")

        except ValueError as e:
            print("Menu Error:", e)

        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            break

        except Exception:
            logging.exception("Unexpected error occurred.")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")

    except Exception:
        logging.exception("Unexpected error occurred.")
