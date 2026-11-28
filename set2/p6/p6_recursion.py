# P6: - Recursion Toolkit



# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# Base case: If n is 0 or 1, return n.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: Return False if the list is empty.
# Base case: Return True if the first item matches.
# Recursive call: Search the remaining items.
def search(items, target):
    if len(items) == 0:
        return False

    if items[0].strip().lower() == target.strip().lower():
        return True

    return search(items[1:], target)


# Main Menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                n = int(input("Enter a number (0-100): "))

                if 0 <= n <= 100:
                    print("Factorial:", factorial(n))
                else:
                    print("Please enter a number from 0 to 100.")

            except ValueError:
                print("Invalid input. Enter a whole number.")

        elif choice == "2":
            try:
                n = int(input("Enter number of terms (1-20): "))

                if 1 <= n <= 20:
                    print("Fibonacci Sequence:")

                    for i in range(n):
                        print(fibonacci(i), end=" ")

                    print()
                else:
                    print("Please enter a number from 1 to 20.")

            except ValueError:
                print("Invalid input. Enter a whole number.")

        elif choice == "3":
            try:
                n = int(input("Enter a number (0-100): "))

                if 0 <= n <= 100:
                    print("Sum:", sum_numbers(n))
                else:
                    print("Please enter a number from 0 to 100.")

            except ValueError:
                print("Invalid input. Enter a whole number.")

        elif choice == "4":
            items = input("Enter items separated by commas: ").split(",")
            target = input("Enter item to search: ").strip()

            if not target:
                print("Search item cannot be empty.")
            elif search(items, target):
                print("Item found!")
            else:
                print("Item not found!")

        elif choice == "5":
            print("Thank you for using Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
