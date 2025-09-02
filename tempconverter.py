# === Temperature Converter ===

def get_choice():
    # Ask for conversion direction (1 or 2)
    print("Choose conversion:")
    print("1) Celsius → Fahrenheit")
    print("2) Fahrenheit → Celsius")
    choice = input("> ")

    if choice == "1":
        return 1
    elif choice == "2":
        return 2
    else:
        return None

def get_temperature():
    # Ask for number input
    user_input = input("Enter temperature: ")
    try:
        temp = float(user_input)
        return temp
    except ValueError:
        return None

def c_to_f(celsius):
    # Convert to Fahrenheit
    return (celsius * 9/5) + 32

def f_to_c(fahrenheit):
    # Convert to Celsius
    return (fahrenheit - 32) * 5/9

def main():
    print("=== Temperature Converter ===")

    while True:
        # 1) choice
        choice = get_choice()
        if choice is None:
            print("Invalid choice. Please enter 1 or 2.\n")
            continue

        # 2) temperature
        temp = get_temperature()
        if temp is None:
            print("Invalid temperature. Please enter a number.\n")
            continue

        # 3) convert
        if choice == 1:
            result = c_to_f(temp)
            print(f"Result: {temp:.1f} °C = {result:.1f} °F\n")
        else:  # choice == 2
            result = f_to_c(temp)
            print(f"Result: {temp:.1f} °F = {result:.1f} °C\n")

        # 4) repeat?
        again = input("Convert again? (y/n): ").strip().lower()
        if again == "n":
            print("Goodbye!")
            break
        print()  # spacing

if __name__ == "__main__":
    main()
