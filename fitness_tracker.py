import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


class FitnessTracker:
    def __init__(self, filename="fitness_activities.csv"):
        self.filename = filename
        try:
            self.activities = pd.read_csv(filename)
        except FileNotFoundError:
            self.activities = pd.DataFrame(columns=[
                "Date", "Activity Type", "Duration (Minutes)", "Calories Burned"
            ])
            self.save_data()

    def save_data(self):
        self.activities.to_csv(self.filename, index=False)

    def log_activity(self, date, activity_type, duration, calories):
        new_activity = {
            "Date": date,
            "Activity Type": activity_type,
            "Duration (Minutes)": duration,
            "Calories Burned": calories
        }
        self.activities.loc[len(self.activities)] = new_activity
        self.save_data()
        print("Activity added successfully.\n")

    def calculate_metrics(self):
        if self.activities.empty:
            print("No activities found.\n")
            return

        durations = np.array(self.activities["Duration (Minutes)"])
        calories = np.array(self.activities["Calories Burned"])
        daily_calories = self.activities.groupby("Date")["Calories Burned"].sum().sort_index()

        print("\n--- Fitness Metrics ---")
        print("Total activities:", len(self.activities))
        print("Total calories burned:", round(np.sum(calories), 2))
        print("Average duration:", round(np.mean(durations), 2), "minutes")
        print("Average daily calories:", round(np.mean(daily_calories), 2))
        print("\nActivity frequency:")
        print(self.activities["Activity Type"].value_counts().to_string())

        if len(daily_calories) > 1 and daily_calories.iloc[0] != 0:
            change = ((daily_calories.iloc[-1] - daily_calories.iloc[0])
                      / daily_calories.iloc[0]) * 100
            print("Percentage change from first to last day:", round(change, 2), "%")
        print()

    def filter_activities(self, activity_type=None, start_date=None, end_date=None):
        if self.activities.empty:
            print("No activities found.\n")
            return

        result = self.activities

        if activity_type:
            result = result[result["Activity Type"].str.lower() == activity_type.lower()]

        if start_date and end_date:
            result = result[(result["Date"] >= start_date) &
                            (result["Date"] <= end_date)]

        if result.empty:
            print("No matching activities found.\n")
        else:
            print("\n--- Filtered Activities ---")
            print(result.to_string(index=False))
            print()

    def generate_report(self):
        if self.activities.empty:
            print("No activities found.\n")
            return

        print("\n--- Fitness Report ---")
        self.calculate_metrics()

        print("Total time spent on each activity:")
        time_by_activity = self.activities.groupby("Activity Type")[
            "Duration (Minutes)"
        ].sum()
        print(time_by_activity.to_string())

        calories_per_minute = (self.activities["Calories Burned"] /
                               self.activities["Duration (Minutes)"])
        print("\nAverage calories per minute:", round(np.mean(calories_per_minute), 2))
        print()

    def show_visualizations(self):
        if self.activities.empty:
            print("No activities available for charts.\n")
            return

        # Bar chart: time spent on each activity.
        time_by_activity = self.activities.groupby("Activity Type")[
            "Duration (Minutes)"
        ].sum()
        time_by_activity.plot(kind="bar", title="Time Spent on Each Activity")
        plt.xlabel("Activity Type")
        plt.ylabel("Minutes")
        plt.tight_layout()
        plt.show()

        # Line graph: calories burned over time.
        daily_calories = self.activities.groupby("Date")["Calories Burned"].sum().sort_index()
        plt.plot(daily_calories.index, daily_calories.values, marker="o")
        plt.title("Calories Burned Over Time")
        plt.xlabel("Date")
        plt.ylabel("Calories Burned")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

        # Pie chart: percentage of activities.
        activity_count = self.activities["Activity Type"].value_counts()
        plt.pie(activity_count, labels=activity_count.index, autopct="%1.1f%%")
        plt.title("Activity Distribution")
        plt.show()

        # Heatmap: correlation between duration and calories.
        numbers = self.activities[["Duration (Minutes)", "Calories Burned"]]
        sns.heatmap(numbers.corr(), annot=True)
        plt.title("Duration and Calories Correlation")
        plt.tight_layout()
        plt.show()


def get_date(message):
    while True:
        date = input(message)
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Enter the date in YYYY-MM-DD format.")


def get_positive_number(message):
    while True:
        try:
            number = float(input(message))
            if number > 0:
                return number
            print("Enter a number greater than zero.")
        except ValueError:
            print("Enter a valid number.")


def main():
    tracker = FitnessTracker()
    activity_types = ["Running", "Yoga", "Cycling", "Walking", "Gym"]

    while True:
        print("===== PERSONAL FITNESS TRACKER =====")
        print("1. Add activity")
        print("2. Calculate fitness metrics")
        print("3. Filter activities")
        print("4. Generate report")
        print("5. Show charts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            date = get_date("Date (YYYY-MM-DD): ")
            print("Activity examples:", activity_types)
            activity_type = input("Enter activity type: ").strip().title()
            while activity_type == "":
                print("Activity type cannot be empty.")
                activity_type = input("Enter activity type: ").strip().title()
            duration = get_positive_number("Duration in minutes: ")
            calories = get_positive_number("Calories burned: ")
            tracker.log_activity(date, activity_type, duration, calories)

        elif choice == "2":
            tracker.calculate_metrics()

        elif choice == "3":
            print("1. Filter by activity type")
            print("2. Filter by date range")
            filter_choice = input("Enter your choice: ")

            if filter_choice == "1":
                activity_type = input("Enter activity type: ").strip()
                tracker.filter_activities(activity_type=activity_type)
            elif filter_choice == "2":
                start_date = get_date("Start date (YYYY-MM-DD): ")
                end_date = get_date("End date (YYYY-MM-DD): ")
                tracker.filter_activities(start_date=start_date, end_date=end_date)
            else:
                print("Invalid choice.\n")

        elif choice == "4":
            tracker.generate_report()

        elif choice == "5":
            tracker.show_visualizations()

        elif choice == "6":
            print("Thank you for using the Fitness Tracker.")
            break

        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
