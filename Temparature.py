def celsius_to_fahrenheit(celsius):
    """Converts temperature from Celsius to Fahrenheit."""
    # Formula: F = C * (9/5) + 32
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Converts temperature from Fahrenheit to Celsius."""
    # Formula: C = (F - 32) * (5/9)
    return (fahrenheit - 32) * 5 / 9


def run_conversion_program():
    """Main function to run the temperature conversion tool."""
    print("🌡️ Temperature Conversion Program 🌡️")

    while True:
        print("\n--- Menu ---")
        print("1. Convert Celsius to Fahrenheit")
        print("2. Convert Fahrenheit to Celsius")
        print("3. Exit Program")

        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '3':
            print("Exiting the program. Goodbye!")
            break

        if choice in ('1', '2'):
            try:
                # Get the temperature input from the user
                temp_input = float(input("Enter the temperature value: "))

                # Option 1: C -> F
                if choice == '1':
                    result = celsius_to_fahrenheit(temp_input)
                    # Round the result to 2 decimal places for neatness
                    print(f"\nResult: {temp_input}°C is **{result:.2f}°F**")

                # Option 2: F -> C
                elif choice == '2':
                    result = fahrenheit_to_celsius(temp_input)
                    # Round the result to 2 decimal places for neatness
                    print(f"\nResult: {temp_input}°F is **{result:.2f}°C**")

            except ValueError:
                # Handle cases where the user enters non-numeric input (like text)
                print("\n**Error:** Invalid input. Please enter a valid number for the temperature.")
            except Exception as e:
                # Handle any other unexpected errors
                print(f"\nAn unexpected error occurred: {e}")

        else:
            print("\n**Error:** Invalid choice. Please enter 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    run_conversion_program()