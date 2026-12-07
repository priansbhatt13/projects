import os
from datetime import datetime


class JournalManager:
    def __init__(self):
        self.filename = "journal.txt"

    def add_entry(self):
        entry = input("Enter your journal entry: ").strip()

        if entry == "":
            print("Entry cannot be empty.")
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        journal_entry = "[" + timestamp + "]\n" + entry + "\n---\n"

        try:
            if os.path.exists(self.filename):
                # Append mode adds the new entry without removing old entries.
                with open(self.filename, "a", encoding="utf-8") as file:
                    file.write(journal_entry)
            else:
                # Exclusive mode (x) creates a new file only if it does not exist.
                with open(self.filename, "x", encoding="utf-8"):
                    pass

                # Write mode (w) writes the first entry to the newly created file.
                with open(self.filename, "w", encoding="utf-8") as file:
                    file.write(journal_entry)

            print("Entry added successfully!")

        except FileExistsError:
            # Another process may have created the file after the existence check.
            try:
                with open(self.filename, "a", encoding="utf-8") as file:
                    file.write(journal_entry)
                print("Entry added successfully!")
            except (PermissionError, OSError) as error:
                print("Error while saving the entry:", error)

        except PermissionError:
            print("Error: Permission denied. The journal file cannot be changed.")
        except OSError as error:
            print("File error:", error)

    def view_entries(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                content = file.read()

            if content.strip() == "":
                print("Your journal is empty.")
            else:
                print("\nYour Journal Entries:")
                print("---------------------")
                print(content)

        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!")
        except PermissionError:
            print("Error: Permission denied. The journal file cannot be read.")
        except OSError as error:
            print("File error:", error)

    def search_entry(self):
        search_text = input("Enter a keyword or date to search: ").strip()

        if search_text == "":
            print("Please enter a keyword or date.")
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                content = file.read()

            entries = content.split("---")
            found = False

            print("\nMatching Entries:")
            print("-----------------")

            for entry in entries:
                if search_text.lower() in entry.lower():
                    if entry.strip() != "":
                        print(entry.strip())
                        print("-----------------")
                        found = True

            if not found:
                print("No entries were found for:", search_text)

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
        except PermissionError:
            print("Error: Permission denied. The journal file cannot be read.")
        except OSError as error:
            print("File error:", error)

    def delete_all_entries(self):
        if not os.path.exists(self.filename):
            print("No journal entries to delete.")
            return

        confirmation = input(
            "Are you sure you want to delete all entries? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":
            try:
                # Remove the file so the journal is deleted, as required.
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            except FileNotFoundError:
                print("No journal entries to delete.")
            except PermissionError:
                print("Error: Permission denied. The journal file cannot be deleted.")
            except OSError as error:
                print("File error:", error)
        else:
            print("Deletion cancelled. Your journal is safe.")

    def show_menu(self):
        print("\nWelcome to Personal Journal Manager!")
        print("Please select an option:")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_entry()
            elif choice == "2":
                self.view_entries()
            elif choice == "3":
                self.search_entry()
            elif choice == "4":
                self.delete_all_entries()
            elif choice == "5":
                print("Thank you for using Personal Journal Manager. Goodbye!")
                break
            else:
                print("Invalid option. Please select a valid option from the menu.")


# Create an object of the JournalManager class and run the program.
journal = JournalManager()
journal.run()
