# P4: Safe Menu Program using exception handling


def divide_numbers():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        result = first / second
    except ValueError:
        print("Error: Please enter numeric values.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    else:
        print(f"Result: {result}")
    finally:
        print("Division operation finished.")


def open_file():
    try:
        filename = input("Enter the file name (example: sample.txt): ").strip()
        with open(filename, "r", encoding="utf-8") as file:
            contents = file.read()
    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    else:
        print("\n===== FILE CONTENTS =====")
        print(contents if contents else "(The file is empty.)")
    finally:
        print("File operation finished.")


def main():
    while True:
        print("\n===== SAFE MENU PROGRAM =====")
        print("1. Divide two numbers")
        print("2. Open and read a file")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Program closed.")
            break
        else:
            print("Invalid menu choice. Select 1, 2, or 3.")


if __name__ == "__main__":
    main()
