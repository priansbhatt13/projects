"""
Student Data Organizer
PR. 3 - Collection Manipulator

A menu-driven console program that manages student records using:
  * String formatting and manipulation (f-strings, .format(), % formatting)
  * Collections: List, Tuple, Set, Dictionary
  * Mutability vs. immutability
  * Type casting and the `del` keyword

Data layout
-----------
students (list)                      -> all student records
  +-- record (dict)                  -> {student_id: info}
        +-- info (dict)
              "name"     : str
              "age"      : int
              "grade"    : str
              "subjects" : list[str]            (built from a set -> no duplicates)
              "identity" : (student_id, dob)    (tuple -> immutable)
"""

from datetime import datetime

MENU = """
Select an option:
1. Add Student
2. Display All Students
3. Update Student Information
4. Delete Student
5. Display Subjects Offered
6. Exit"""


# ---------------------------------------------------------------------------
# Input helpers (type casting + validation)
# ---------------------------------------------------------------------------
def read_text(prompt):
    """Keep asking until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  This field cannot be empty.")


def read_int(prompt, minimum=None, maximum=None):
    """Read a string and cast it to int, re-asking on bad input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # type casting: str -> int
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  Value must be at most {maximum}.")
            continue
        return value


def read_dob(prompt):
    """Read a date of birth in YYYY-MM-DD format and validate it."""
    while True:
        raw = input(prompt).strip()
        try:
            dob = datetime.strptime(raw, "%Y-%m-%d")
        except ValueError:
            print("  Please use the format YYYY-MM-DD (e.g., 2002-05-14).")
            continue
        if dob > datetime.now():
            print("  Date of birth cannot be in the future.")
            continue
        return raw


def parse_subjects(raw_text):
    """
    Turn 'math, Science,  english, math' into ['Math', 'Science', 'English'].

    A set is used to drop duplicates; a list keeps the order the user typed.
    """
    seen = set()
    ordered = []
    for part in raw_text.split(","):
        subject = part.strip().title()  # string manipulation
        if subject and subject not in seen:
            seen.add(subject)
            ordered.append(subject)
    return ordered


def read_subjects(prompt):
    """Ask for comma-separated subjects until at least one is given."""
    while True:
        subjects = parse_subjects(input(prompt))
        if subjects:
            return subjects
        print("  Please enter at least one subject.")


def find_index(students, student_id):
    """Return the list position of the record with this ID, or None."""
    for index, record in enumerate(students):
        if student_id in record:
            return index
    return None


# ---------------------------------------------------------------------------
# Menu actions
# ---------------------------------------------------------------------------
def add_student(students):
    print("\nEnter student details:")
    student_id = read_int("Student ID: ", minimum=1)
    if find_index(students, student_id) is not None:
        print(f"A student with ID {student_id} already exists. Nothing added.")
        return

    name = read_text("Name: ").title()
    age = read_int("Age: ", minimum=1, maximum=120)
    grade = read_text("Grade: ")
    dob = read_dob("Date of Birth (YYYY-MM-DD): ")
    subjects = read_subjects("Subjects (comma-separated): ")

    identity = (student_id, dob)  # tuple: unchangeable once set
    record = {
        student_id: {
            "name": name,
            "age": age,
            "grade": grade,
            "subjects": subjects,
            "identity": identity,
        }
    }
    students.append(record)  # list: holds every student record
    print("\nStudent added successfully!")


def display_all_students(students):
    print("\n--- Display All Students ---")
    if not students:
        print("No student records found.")
        return

    for record in students:
        for student_id, info in record.items():
            # f-string formatting
            print(
                f"Student ID: {student_id} | Name: {info['name']} | "
                f"Age: {info['age']} | Grade: {info['grade']} | "
                f"Subjects: {', '.join(info['subjects'])}"
            )


def update_subjects(info):
    print("\n  a. Add subjects")
    print("  b. Remove subjects")
    print("  c. Replace all subjects")
    while True:
        option = input("  Choose a, b or c: ").strip().lower()
        if option in ("a", "b", "c"):
            break
        print("  Please choose a, b or c.")

    if option == "a":
        new_subjects = read_subjects("  Subjects to add (comma-separated): ")
        existing = set(info["subjects"])
        for subject in new_subjects:
            if subject not in existing:
                info["subjects"].append(subject)  # list is mutable
    elif option == "b":
        to_remove = set(parse_subjects(input("  Subjects to remove (comma-separated): ")))
        info["subjects"] = [s for s in info["subjects"] if s not in to_remove]
    else:
        info["subjects"] = read_subjects("  New subjects (comma-separated): ")


def update_student(students):
    print("\n--- Update Student Information ---")
    student_id = read_int("Enter Student ID to update: ")
    index = find_index(students, student_id)
    if index is None:
        print(f"No student found with ID {student_id}.")
        return

    info = students[index][student_id]
    print("\nWhat would you like to update?")
    print("1. Name")
    print("2. Age")
    print("3. Grade")
    print("4. Subjects")
    print("5. Student ID / Date of Birth")
    choice = read_int("Enter your choice: ", minimum=1, maximum=5)

    if choice == 1:
        info["name"] = read_text("New name: ").title()
    elif choice == 2:
        info["age"] = read_int("New age: ", minimum=1, maximum=120)
    elif choice == 3:
        info["grade"] = read_text("New grade: ")
    elif choice == 4:
        update_subjects(info)
    else:
        # Demonstrates tuple immutability: assignment raises TypeError.
        identity = info["identity"]
        print(f"Current ID: {identity[0]}, Date of Birth: {identity[1]}")
        new_dob = read_dob("Try a new Date of Birth (YYYY-MM-DD): ")
        try:
            identity[1] = new_dob
        except TypeError as error:
            print("Student ID and Date of Birth are stored in a tuple and")
            print("cannot be changed once set.")
            print(f"(Python says: {error})")
        return

    # % formatting
    print("\nStudent updated: ID %d | Name: %s | Age: %d | Grade: %s | Subjects: %s"
          % (student_id, info["name"], info["age"], info["grade"],
             ", ".join(info["subjects"])))


def delete_student(students):
    print("\n--- Delete Student ---")
    student_id = read_int("Enter Student ID to delete: ")
    index = find_index(students, student_id)
    if index is None:
        print(f"No student found with ID {student_id}.")
        return

    name = students[index][student_id]["name"]
    del students[index]  # del removes the record from the main list
    # str.format() formatting
    print("Deleted record for {} (ID {}).".format(name, student_id))


def display_subjects_offered(students):
    print("\n--- Subjects Offered ---")
    all_subjects = set()  # set: guarantees every subject appears once
    for record in students:
        for info in record.values():
            all_subjects.update(info["subjects"])

    if not all_subjects:
        print("No subjects available yet.")
        return

    for number, subject in enumerate(sorted(all_subjects), start=1):
        print("%d. %s" % (number, subject))  # % formatting
    print("Total unique subjects: {}".format(len(all_subjects)))


# ---------------------------------------------------------------------------
# Program flow
# ---------------------------------------------------------------------------
def show_welcome():
    print("Welcome to the Student Data Organizer!")
    print("\nWith this program you can:")
    print("  - Add students (ID, name, age, grade, date of birth, subjects)")
    print("  - View all student records")
    print("  - Update a student's name, age, grade or subjects")
    print("  - Delete a student by ID")
    print("  - See every unique subject offered")


def main():
    students = []  # main list of all student records
    actions = {
        1: add_student,
        2: display_all_students,
        3: update_student,
        4: delete_student,
        5: display_subjects_offered,
    }

    show_welcome()
    try:
        while True:
            print(MENU)
            choice = read_int("Enter your choice: ")
            if choice == 6:
                break
            action = actions.get(choice)
            if action is None:
                print("Invalid choice. Please enter a number from 1 to 6.")
                continue
            action(students)
    except (KeyboardInterrupt, EOFError):
        print()

    print("\nThank you for using the Student Data Organizer. Goodbye!")


if __name__ == "__main__":
    main()
