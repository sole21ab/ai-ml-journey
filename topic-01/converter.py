while True:
    # Display the menu
    print("\n=== Unit Converter ===")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Kilograms to Pounds")
    print("4. Exit")

    # Ask the user to select an option
    choice = input("\nSelect an option (1-4): ")

    # Handle exit option
    if choice == "4":
        print("Program Terminated.")
        break

    # Handle Kilometers to Miles
    elif choice == "1":
        try:
            km = float(input("Enter kilometers: "))
            miles = km * 0.621371
            print(f"{km} kilometers = {round(miles, 2)} miles")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    # Handle Celsius to Fahrenheit
    elif choice == "2":
        try:
            celsius = float(input("Enter Celsius: "))
            fahrenheit = (celsius * 9 / 5) + 32
            print(f"{celsius} Celsius = {round(fahrenheit, 2)} Fahrenheit")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    # Handle Kilograms to Pounds
    elif choice == "3":
        try:
            kg = float(input("Enter kilograms: "))
            pounds = kg * 2.20462
            print(f"{kg} kilograms = {round(pounds, 2)} pounds")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

    # Handle invalid menu selection
    else:
        print("Invalid selection. Please choose 1, 2, 3, or 4.")