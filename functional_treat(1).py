
dataset = []
data_type = 0
dataset_summary = {}


def show_values(*values):
    """Accept any number of values using *args and display them."""
    print("Values:", values)


def show_summary_details(**details):
    """Accept keyword arguments using **kwargs and display a dataset summary."""
    print("\nDataset Summary:")
    for key, value in details.items():
        print("-", key, ":", value)


def get_flat_data():
    """Return all numbers as one 1D list, even when the dataset is 2D."""
    if data_type == 1:
        return dataset
    else:
        flat_data = []
        for row in dataset:
            for value in row:
                flat_data.append(value)
        return flat_data


def input_data():
    """Allow the user to enter a 1D or 2D list or load sample data."""
    global dataset, data_type, dataset_summary

    print("\nChoose data type:")
    print("1. One-dimensional list (1D)")
    print("2. Two-dimensional list (2D)")
    choice = input("Enter your choice: ")

    if choice != "1" and choice != "2":
        print("Invalid data type choice.")
        return

    data_type = int(choice)

    print("\nChoose input method:")
    print("1. Enter data manually")
    print("2. Use sample data")
    method = input("Enter your choice: ")

    if method == "2":
        if data_type == 1:
            dataset = [34, 12, 56, 78, 43, 21, 90]
        else:
            dataset = [
                [34, 12, 56],
                [78, 43, 21],
                [90, 15, 60]
            ]
        print("Sample data loaded successfully!")

    elif method == "1":
        if data_type == 1:
            user_input = input("Enter numbers separated by spaces: ")
            try:
                dataset = [float(value) for value in user_input.split()]
            except ValueError:
                print("Please enter numbers only.")
                dataset = []
                return
        else:
            rows = int(input("How many rows do you want? "))
            columns = int(input("How many values in each row? "))
            new_dataset = []

            for row_number in range(rows):
                while True:
                    user_input = input(
                        "Enter values for row " + str(row_number + 1)
                        + ", separated by spaces: "
                    )
                    try:
                        row = [float(value) for value in user_input.split()]
                        if len(row) != columns:
                            print("Please enter exactly", columns, "values.")
                        else:
                            new_dataset.append(row)
                            break
                    except ValueError:
                        print("Please enter numbers only.")

            dataset = new_dataset
        print("Data has been stored successfully!")

    else:
        print("Invalid input method.")
        return

    dataset_summary = {}
    print("Current data:")
    display_data()


def display_data():
    """Display the current 1D list or 2D list in a readable format."""
    if len(dataset) == 0:
        print("No data available. Please input data first.")
    elif data_type == 1:
        print(dataset)
    else:
        print("2D Data:")
        for row in dataset:
            print(row)


def calculate_basic_summary():
    """Use built-in functions to calculate basic statistics of the data."""
    numbers = get_flat_data()

    if len(numbers) == 0:
        print("No data available. Please input data first.")
        return

    total_elements = len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = total / total_elements

    print("\nData Summary:")
    print("- Total elements:", total_elements)
    print("- Minimum value:", minimum)
    print("- Maximum value:", maximum)
    print("- Sum of all values:", total)
    print("- Average value:", round(average, 2))

    # Demonstrate *args by passing all values to one function.
    show_values(*numbers)


def factorial(number):
    """Calculate the factorial of a number using recursion."""
    if number == 0 or number == 1:
        return 1
    else:
        return number * factorial(number - 1)


def calculate_factorial():
    """Ask for a number and display its factorial using recursion."""
    try:
        number = int(input("Enter a non-negative whole number: "))
        if number < 0:
            print("Please enter a non-negative number.")
        elif number > 900:
            print("Please enter a number of 900 or less.")
        else:
            print("Factorial of", number, "is:", factorial(number))
    except ValueError:
        print("Please enter a whole number.")


def filter_data():
    """Filter values using lambda and filter, with an optional map transformation."""
    numbers = get_flat_data()

    if len(numbers) == 0:
        print("No data available. Please input data first.")
        return

    try:
        threshold = float(input("Enter a threshold value: "))
        print("1. Display values greater than or equal to the threshold")
        print("2. Display values less than or equal to the threshold")
        choice = input("Enter your choice: ")

        if choice == "1":
            filtered_data = list(filter(lambda value: value >= threshold, numbers))
            print("Filtered values (>= threshold):", filtered_data)
        elif choice == "2":
            filtered_data = list(filter(lambda value: value <= threshold, numbers))
            print("Filtered values (<= threshold):", filtered_data)
        else:
            print("Invalid choice.")
            return

        transform = input("Do you want to double the filtered values? (y/n): ")
        if transform.lower() == "y":
            doubled_data = list(map(lambda value: value * 2, filtered_data))
            print("Doubled filtered values:", doubled_data)

    except ValueError:
        print("Please enter a valid number.")


def sort_data():
    """Sort a 1D list with sort() or sort each row of a 2D list with sorted()."""
    global dataset

    if len(dataset) == 0:
        print("No data available. Please input data first.")
        return

    print("1. Ascending order")
    print("2. Descending order")
    choice = input("Enter your choice: ")

    if choice == "1":
        reverse_order = False
    elif choice == "2":
        reverse_order = True
    else:
        print("Invalid sorting choice.")
        return

    if data_type == 1:
        # sort() changes the original 1D list.
        dataset.sort(reverse=reverse_order)
        print("Sorted 1D data:", dataset)
    else:
        # sorted() creates a new sorted list for each row.
        sorted_dataset = []
        for row in dataset:
            sorted_dataset.append(sorted(row, reverse=reverse_order))
        dataset = sorted_dataset
        print("Sorted rows in 2D data:")
        display_data()


def get_dataset_statistics():
    """Return minimum, maximum, sum, and average as multiple values."""
    numbers = get_flat_data()

    if len(numbers) == 0:
        return None, None, None, None

    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = total / len(numbers)

    return minimum, maximum, total, average


def display_dataset_statistics():
    """Display statistics returned by a function as multiple values."""
    global dataset_summary

    minimum, maximum, total, average = get_dataset_statistics()

    if minimum is None:
        print("No data available. Please input data first.")
        return

    print("\nDataset Statistics:")
    print("- Minimum value:", minimum)
    print("- Maximum value:", maximum)
    print("- Sum of all values:", total)
    print("- Average value:", round(average, 2))

    # The global keyword lets this function update the shared summary.
    dataset_summary = {
        "Total elements": len(get_flat_data()),
        "Minimum": minimum,
        "Maximum": maximum,
        "Sum": total,
        "Average": round(average, 2)
    }

    # Demonstrate **kwargs by sending the summary as keyword arguments.
    show_summary_details(**dataset_summary)


def display_function_documentation():
    """Print the documentation (__doc__) of the project's main functions."""
    print("\nFunction Documentation:")
    print("input_data:", input_data.__doc__)
    print("display_data:", display_data.__doc__)
    print("calculate_basic_summary:", calculate_basic_summary.__doc__)
    print("factorial:", factorial.__doc__)
    print("filter_data:", filter_data.__doc__)
    print("sort_data:", sort_data.__doc__)
    print("get_dataset_statistics:", get_dataset_statistics.__doc__)


def main():
    """Display the main menu and run the Data Analyzer and Transformer."""
    print("Welcome to the Data Analyzer and Transformer Program")

    while True:
        print("\nMain Menu:")
        print("1. Input Data (1D or 2D)")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Display Function Documentation")
        print("8. Display Current Data")
        print("9. Exit Program")

        choice = input("Please enter your choice: ")

        if choice == "1":
            input_data()
        elif choice == "2":
            calculate_basic_summary()
        elif choice == "3":
            calculate_factorial()
        elif choice == "4":
            filter_data()
        elif choice == "5":
            sort_data()
        elif choice == "6":
            display_dataset_statistics()
        elif choice == "7":
            display_function_documentation()
        elif choice == "8":
            display_data()
        elif choice == "9":
            print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 9.")


main()
