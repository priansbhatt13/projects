import numpy as np


class DataAnalytics:
    """Stores one NumPy array and performs operations on it."""

    def __init__(self, array=None):
        # Two underscores make the attribute private (encapsulation)
        self.__array = array

    # ---------- basic helpers ----------
    def has_array(self):
        return self.__array is not None

    def get_array(self):
        return self.__array

    @classmethod
    def from_values(cls, values, shape):
        """Class method: build an object from a list and a shape."""
        return cls(np.array(values).reshape(shape))

    @staticmethod
    def read_numbers(text):
        """Static method: turn '1 2 3' into [1, 2, 3]."""
        numbers = [float(x) for x in text.split()]
        if all(n.is_integer() for n in numbers):
            numbers = [int(n) for n in numbers]
        return numbers

    def __make_same_shape(self, values):
        """Private method: shape new values like the stored array."""
        return np.array(values).reshape(self.__array.shape)

    # ---------- indexing and slicing ----------
    def index(self, positions):
        return self.__array[tuple(positions)]

    def slice(self, ranges):
        return self.__array[tuple(ranges)]

    # ---------- mathematics ----------
    def calculate(self, values, choice):
        second = self.__make_same_shape(values)
        if choice == "1":
            result = self.__array + second
        elif choice == "2":
            result = self.__array - second
        elif choice == "3":
            result = self.__array * second
        else:
            if np.any(second == 0):
                raise ValueError("Cannot divide by zero.")
            result = self.__array / second
        return second, result

    def dot_product(self, second):
        return np.dot(self.__array, second)

    def matrix_multiply(self, second):
        return np.matmul(self.__array, second)

    # ---------- combine and split ----------
    def combine(self, values):
        second = self.__make_same_shape(values)
        return second, np.concatenate((self.__array, second), axis=0)

    def split(self, parts):
        return np.array_split(self.__array, parts, axis=0)

    # ---------- search, sort, filter ----------
    def search(self, value):
        return np.argwhere(self.__array == value)

    def sort(self, descending=False):
        # Sorts along the last axis (each row of a 2D array)
        result = np.sort(self.__array, axis=-1)
        if descending:
            result = np.flip(result, axis=-1)
        return result

    def filter(self, condition, value):
        a = self.__array
        if condition == ">":
            return a[a > value]
        if condition == "<":
            return a[a < value]
        if condition == ">=":
            return a[a >= value]
        if condition == "<=":
            return a[a <= value]
        if condition == "==":
            return a[a == value]
        if condition == "!=":
            return a[a != value]
        raise ValueError("Unknown condition.")

    # ---------- aggregates and statistics ----------
    def aggregate(self, choice):
        functions = {
            "1": ("Sum", np.sum),
            "2": ("Mean", np.mean),
            "3": ("Median", np.median),
            "4": ("Standard Deviation", np.std),
            "5": ("Variance", np.var),
            "6": ("Minimum", np.min),
            "7": ("Maximum", np.max),
        }
        name, function = functions[choice]
        return name, function(self.__array)

    def percentile(self, p):
        return np.percentile(self.__array, p)

    def correlation(self, values):
        second = self.__make_same_shape(values)
        return np.corrcoef(self.__array.ravel(), second.ravel())[0, 1]


# ================= USER INTERFACE =================

def ask_values(message, data):
    size = data.get_array().size
    values = data.read_numbers(input(f"{message} ({size} elements separated by space): "))
    if len(values) != size:
        raise ValueError(f"Please enter exactly {size} elements.")
    return values


def create_array():
    print("\nSelect the type of array to create:")
    print("1. 1D Array\n2. 2D Array\n3. 3D Array")
    choice = input("Enter your choice: ")

    if choice == "1":
        names = ["elements"]
    elif choice == "2":
        names = ["rows", "columns"]
    elif choice == "3":
        names = ["layers", "rows", "columns"]
    else:
        raise ValueError("Invalid choice.")

    shape = []
    for name in names:
        number = int(input(f"Enter the number of {name}: "))
        if number <= 0:
            raise ValueError("Size must be greater than 0.")
        shape.append(number)

    size = int(np.prod(shape))
    text = input(f"Enter {size} elements for the array separated by space: ")
    values = DataAnalytics.read_numbers(text)
    if len(values) != size:
        raise ValueError(f"Please enter exactly {size} elements.")

    data = DataAnalytics.from_values(values, shape)
    print("\nArray created successfully:")
    print(data.get_array())
    return data


def index_and_slice(data):
    shape = data.get_array().shape
    names = ["layer", "row", "column"][-len(shape):]
    if len(shape) == 1:
        names = ["element"]

    while True:
        print("\nChoose an operation:")
        print("1. Indexing\n2. Slicing\n3. Go Back")
        choice = input("Enter your choice: ")

        if choice == "1":
            positions = [int(input(f"Enter the {n} index: ")) for n in names]
            print("Element:", data.index(positions))
        elif choice == "2":
            ranges = []
            for n in names:
                start, end = input(f"Enter the {n} range (start:end): ").split(":")
                ranges.append(slice(int(start) if start else None,
                                    int(end) if end else None))
            print("\nSliced Array:")
            print(data.slice(ranges))
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def math_menu(data):
    print("\nChoose a mathematical operation:")
    print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
    print("5. Dot Product\n6. Matrix Multiplication")
    choice = input("Enter your choice: ")

    if choice in ["1", "2", "3", "4"]:
        values = ask_values("Enter the same-size array elements", data)
        second, result = data.calculate(values, choice)
    elif choice in ["5", "6"]:
        if data.get_array().ndim != 2:
            raise ValueError("This needs a 2D array.")
        rows = data.get_array().shape[1]
        columns = int(input(f"Second array has {rows} rows. Enter its columns: "))
        values = data.read_numbers(input(f"Enter {rows * columns} elements: "))
        second = np.array(values).reshape(rows, columns)
        if choice == "5":
            result = data.dot_product(second)
        else:
            result = data.matrix_multiply(second)
    else:
        raise ValueError("Invalid choice.")

    print("\nOriginal Array:", data.get_array(), sep="\n")
    print("\nSecond Array:", second, sep="\n")
    print("\nResult:", result, sep="\n")


def combine_split_menu(data):
    print("\nChoose an option:\n1. Combine Arrays\n2. Split Array")
    choice = input("Enter your choice: ")

    if choice == "1":
        values = ask_values("Enter the elements of another array to combine", data)
        second, result = data.combine(values)
        print("\nOriginal Array:", data.get_array(), sep="\n")
        print("\nSecond Array:", second, sep="\n")
        print("\nCombined Array:", result, sep="\n")
    elif choice == "2":
        parts = int(input("Enter the number of parts: "))
        if parts < 1 or parts > data.get_array().shape[0]:
            raise ValueError("Parts must be between 1 and the first dimension size.")
        for number, part in enumerate(data.split(parts), start=1):
            print(f"\nPart {number}:", part, sep="\n")
    else:
        raise ValueError("Invalid choice.")


def search_menu(data):
    print("\nChoose an option:")
    print("1. Search a value\n2. Sort the array\n3. Filter values")
    choice = input("Enter your choice: ")

    if choice == "1":
        value = float(input("Enter the value to search: "))
        positions = data.search(value)
        if len(positions) == 0:
            print("Value not found.")
        else:
            print("Found at index:", positions.tolist())
    elif choice == "2":
        order = input("1. Ascending  2. Descending: ")
        if order not in ["1", "2"]:
            raise ValueError("Invalid choice.")
        print("\nOriginal Array:", data.get_array(), sep="\n")
        print("\nSorted Array:", data.sort(order == "2"), sep="\n")
    elif choice == "3":
        condition = input("Enter condition (>, <, >=, <=, ==, !=): ")
        value = float(input("Enter the value: "))
        print("Filtered values:", data.filter(condition, value))
    else:
        raise ValueError("Invalid choice.")


def statistics_menu(data):
    print("\nChoose an aggregate/statistical operation:")
    print("1. Sum\n2. Mean\n3. Median\n4. Standard Deviation\n5. Variance")
    print("6. Minimum\n7. Maximum\n8. Percentile\n9. Correlation Coefficient")
    choice = input("Enter your choice: ")

    print("\nOriginal Array:", data.get_array(), sep="\n")
    if choice in ["1", "2", "3", "4", "5", "6", "7"]:
        name, result = data.aggregate(choice)
        print(f"\n{name} of Array: {result}")
    elif choice == "8":
        p = float(input("Enter percentile (0-100): "))
        print(f"{p}th Percentile: {data.percentile(p)}")
    elif choice == "9":
        values = ask_values("Enter the second array", data)
        print("Correlation Coefficient:", data.correlation(values))
    else:
        print("Invalid choice.")


def main():
    data = DataAnalytics()
    print("Welcome to the NumPy Analyzer!")
    print("=" * 35)

    while True:
        print("\nChoose an option:")
        print("1. Create a Numpy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "6":
            print("\nThank you for using the NumPy Analyzer! Goodbye!")
            break
        if choice not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice. Please enter 1 to 6.")
            continue
        if choice != "1" and not data.has_array():
            print("Please create an array first (option 1).")
            continue

        # Show a friendly message instead of crashing on wrong input
        try:
            if choice == "1":
                data = create_array()
                index_and_slice(data)
            elif choice == "2":
                math_menu(data)
            elif choice == "3":
                combine_split_menu(data)
            elif choice == "4":
                search_menu(data)
            else:
                statistics_menu(data)
        except (ValueError, IndexError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
