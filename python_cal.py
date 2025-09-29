while True:
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (×)")
    print("4. Division (÷)")
    print("5. Check Even or Odd")
    print("6. Calculate Percentage")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a + b)

    elif choice == '2':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a - b)

    elif choice == '3':
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", a * b)

    elif choice == '4':
        a = float(input("Enter numerator: "))
        b = float(input("Enter denominator: "))
        if b == 0:
            print("Error: Cannot divide by zero.")
        else:
            print("Result:", a / b)

    elif choice == '5':
        n = int(input("Enter an integer: "))
        if n % 2 == 0:
            print(n, "is Even")
        else:
            print(n, "is Odd")

    elif choice == '6':
        part = float(input("Enter part value: "))
        whole = float(input("Enter whole value: "))
        if whole == 0:
            print("Error: Cannot divide by zero.")
        else:
            percentage = (part / whole) * 100
            print("Percentage:", percentage, "%")

    elif choice == '7':
        print("Exiting calculator. Goodbye!")
        break

    else:
        print("Invalid choice. Please select from 1 to 7.")
