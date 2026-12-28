"""Menu-driven application for the Multi-Utility Toolkit."""
from utility_toolkit import (
    current_datetime, date_difference, format_date,
    stopwatch, countdown_timer, factorial, compound_interest,
    trigonometry, area, random_number, random_list,
    random_password, random_otp, generate_uuid,
    create_file, write_file, read_file, append_file
)


def pause():
    input("\nPress Enter to continue...")


def datetime_menu():
    while True:
        print("\nDATETIME AND TIME OPERATIONS")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates")
        print("3. Format a date")
        print("4. Stopwatch")
        print("5. Countdown timer")
        print("6. Back to main menu")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                print("Current date and time:", current_datetime())
            elif choice == "2":
                first = input("First date (YYYY-MM-DD): ")
                second = input("Second date (YYYY-MM-DD): ")
                print("Difference:", date_difference(first, second), "days")
            elif choice == "3":
                value = input("Date (YYYY-MM-DD): ")
                fmt = input("Output format (e.g. %d-%m-%Y): ")
                print("Formatted date:", format_date(value, fmt))
            elif choice == "4":
                print(f"Elapsed time: {stopwatch():.2f} seconds")
            elif choice == "5":
                countdown_timer(int(input("Countdown seconds: ")))
            elif choice == "6":
                return
            else:
                print("Invalid choice.")
        except (ValueError, OSError) as error:
            print("Error:", error)
        pause()


def math_menu():
    while True:
        print("\nMATHEMATICAL OPERATIONS")
        print("1. Calculate factorial")
        print("2. Calculate compound interest")
        print("3. Trigonometric calculations")
        print("4. Area of geometric shapes")
        print("5. Back to main menu")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                print("Factorial:", factorial(int(input("Enter a non-negative integer: "))))
            elif choice == "2":
                p = float(input("Principal amount: "))
                r = float(input("Annual interest rate (%): "))
                t = float(input("Time (years): "))
                n = int(input("Compounds per year (1 for annually): "))
                interest = compound_interest(p, r, t, n)
                print(f"Compound interest: {interest:.2f}")
                print(f"Final amount: {p + interest:.2f}")
            elif choice == "3":
                result = trigonometry(float(input("Angle in degrees: ")))
                for name, value in result.items():
                    print(f"{name}: {'undefined' if value is None else f'{value:.6f}'}")
            elif choice == "4":
                print("Shapes: circle, rectangle, square, triangle")
                shape = input("Shape: ").strip().lower()
                if shape == "circle":
                    dims = (float(input("Radius: ")),)
                elif shape in ("rectangle", "triangle"):
                    if shape == "triangle":
                        mode = input("Enter 1 for base/height or 2 for three sides: ")
                        dims = ((float(input("Base: ")), float(input("Height: ")))
                                if mode == "1" else
                                (float(input("Side a: ")), float(input("Side b: ")), float(input("Side c: "))))
                    else:
                        dims = (float(input("Length: ")), float(input("Width: ")))
                elif shape == "square":
                    dims = (float(input("Side: ")),)
                else:
                    raise ValueError("Unknown shape.")
                print(f"Area: {area(shape, *dims):.4f}")
            elif choice == "5":
                return
            else:
                print("Invalid choice.")
        except (ValueError, OverflowError) as error:
            print("Error:", error)
        pause()


def random_menu():
    while True:
        print("\nRANDOM DATA GENERATION")
        print("1. Generate random number")
        print("2. Generate random list")
        print("3. Create random password")
        print("4. Generate random OTP")
        print("5. Back to main menu")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                low = int(input("Minimum: "))
                high = int(input("Maximum: "))
                print("Random number:", random_number(low, high))
            elif choice == "2":
                length = int(input("List length: "))
                low = int(input("Minimum value: "))
                high = int(input("Maximum value: "))
                print("Random list:", random_list(length, low, high))
            elif choice == "3":
                print("Generated password:", random_password(int(input("Password length (minimum 4): "))))
            elif choice == "4":
                length = int(input("OTP length (default 6): ") or "6")
                print("Generated OTP:", random_otp(length))
            elif choice == "5":
                return
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)
        pause()


def file_menu():
    while True:
        print("\nFILE OPERATIONS (CUSTOM MODULE)")
        print("1. Create a new file")
        print("2. Write to a file (overwrite)")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to main menu")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                print("File created:", create_file(input("File name: ")))
            elif choice == "2":
                name = input("File name: ")
                content = input("Text to write: ")
                write_file(name, content)
                print("Data written successfully.")
            elif choice == "3":
                print("\nFile content:\n", read_file(input("File name: ")))
            elif choice == "4":
                name = input("File name: ")
                content = input("Text to append: ")
                append_file(name, content + "\n")
                print("Data appended successfully.")
            elif choice == "5":
                return
            else:
                print("Invalid choice.")
        except (ValueError, OSError) as error:
            print("Error:", error)
        pause()


def explore_modules():
    import datetime, time, math, random, uuid
    from utility_toolkit import datetime_tools, math_tools, random_tools, uuid_tools, file_tools

    modules = {
        "datetime": datetime, "time": time, "math": math,
        "random": random, "uuid": uuid,
        "datetime_tools": datetime_tools, "math_tools": math_tools,
        "random_tools": random_tools, "uuid_tools": uuid_tools,
        "file_tools": file_tools
    }
    while True:
        print("\nMODULE ATTRIBUTE EXPLORER")
        print("Available modules:", ", ".join(modules))
        print("Type a module name, or 0 to return.")
        name = input("Module: ").strip()
        if name == "0":
            return
        module = modules.get(name)
        if module is None:
            print("Module not available in this explorer.")
            continue
        print(f"\nAttributes in {name}:")
        for attribute in dir(module):
            if not attribute.startswith("__"):
                print(" -", attribute)
        pause()


def main():
    while True:
        print("\n" + "=" * 38)
        print("WELCOME TO MULTI-UTILITY TOOLKIT")
        print("=" * 38)
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                datetime_menu()
            elif choice == "2":
                math_menu()
            elif choice == "3":
                random_menu()
            elif choice == "4":
                print("Generated UUID:", generate_uuid())
                pause()
            elif choice == "5":
                file_menu()
            elif choice == "6":
                explore_modules()
            elif choice == "7":
                print("Thank you for using the Multi-Utility Toolkit!")
                break
            else:
                print("Invalid choice. Please select 1-7.")
        except (ValueError, OSError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
