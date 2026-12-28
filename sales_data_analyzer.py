"""Sales Data Analysis & Visualization Program.

Install: pip install pandas numpy matplotlib seaborn
Run:     python sales_data_analyzer.py
"""
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def create_sample_data(path, rows=100):
    """Create a synthetic sales CSV (used when no dataset exists)."""
    rng = np.random.default_rng(42)
    products = [f"Product {c}" for c in "ABCDE"]
    regions = ["North", "East", "West Coast", "South", "Central"]
    dates = pd.to_datetime("2022-01-01") + pd.to_timedelta(
        np.sort(rng.integers(0, 1095, rows)), unit="D")
    df = pd.DataFrame({
        "SalesID": np.arange(101, 101 + rows),
        "Date": dates,
        "Product": rng.choice(products, rows),
        "Region": rng.choice(regions, rows),
        "Sales": rng.integers(200, 1500, rows),
    })
    df["Profit"] = (df["Sales"] * rng.uniform(0.1, 0.35, rows)).round(2)
    df["Year"] = df["Date"].dt.year
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    df.to_csv(path, index=False)


class SalesDataAnalyzer:
    """Encapsulates all sales data functionality."""

    def __init__(self, file_path=None):
        self.data = None
        self.last_figure = None
        if file_path:
            self.load_data(file_path)

    def __del__(self):
        plt.close("all")

    def __len__(self):  # operator overloading
        return 0 if self.data is None else len(self.data)

    def __add__(self, other):  # operator overloading: analyzer + analyzer
        result = type(self)()
        result.data = pd.concat([self.data, other.data], ignore_index=True)
        return result

    # ---------- Helpers ----------
    def _ready(self):
        if self.data is None:
            print("Please load a dataset first (option 1).")
            return False
        return True

    def _numeric_columns(self):
        return [c for c in self.data.select_dtypes("number").columns
                if c not in ("SalesID", "Year")]

    def _ask_column(self, prompt, numeric=False):
        valid = (self.data.select_dtypes("number").columns if numeric
                 else self.data.columns)
        print("Available columns:", ", ".join(valid))
        name = input(prompt).strip()
        for col in valid:
            if col.lower() == name.lower():
                return col
        raise ValueError(f"Invalid column: '{name}'")

    # ---------- Load, explore, clean ----------
    def load_data(self, file_path):
        try:
            data = pd.read_csv(file_path)
            if data.empty:
                raise ValueError("The file has no rows.")
            if "Date" in data.columns:
                data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
            self.data = data
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print(f"Error: file '{file_path}' was not found.")
        except (pd.errors.EmptyDataError, pd.errors.ParserError,
                ValueError, OSError) as error:
            print(f"Error while loading file: {error}")

    def explore_data(self):
        print("\n== Explore Data ==\n1. Display the first 5 rows\n"
              "2. Display the last 5 rows\n3. Display column names\n"
              "4. Display data types\n5. Display basic info")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            print(self.data.head())
        elif choice == "2":
            print(self.data.tail())
        elif choice == "3":
            print(self.data.columns.tolist())
        elif choice == "4":
            print(self.data.dtypes)
        elif choice == "5":
            self.data.info()
            print(self.data.describe())
        else:
            print("Invalid choice.")

    def clean_data(self):
        print("\n== Handle Missing Data ==\n1. Display rows with missing values\n"
              "2. Fill missing values with mean\n"
              "3. Drop rows with missing values\n"
              "4. Replace missing values with a specific value")
        choice = input("Enter your choice: ").strip()
        missing = self.data[self.data.isnull().any(axis=1)]
        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice.")
        elif missing.empty:
            print("No missing values found in the dataset!")
        elif choice == "1":
            print(missing)
        elif choice == "2":
            means = self.data.mean(numeric_only=True)
            self.data = self.data.fillna(means)
            print("Numeric missing values filled with the mean.")
        elif choice == "3":
            self.data = self.data.dropna().reset_index(drop=True)
            print("Rows with missing values dropped.")
        else:
            column = self._ask_column("Column to fill: ")
            value = input("Replacement value: ")
            if pd.api.types.is_numeric_dtype(self.data[column]):
                value = float(value)
            elif pd.api.types.is_datetime64_any_dtype(self.data[column]):
                value = pd.to_datetime(value)
            self.data[column] = self.data[column].fillna(value)
            print("Missing values replaced.")

    # ---------- DataFrame and NumPy operations ----------
    def numpy_operations(self):
        column = self._ask_column("Numeric column: ", numeric=True)
        array = self.data[column].to_numpy()
        print("First element:", array[0])
        print("Last element:", array[-1])
        print("First five:", array[:5])
        print("Every second (first 10):", array[:10:2])
        print("Reversed last five:", array[-5:][::-1])
        print("Values above mean:", array[array > np.nanmean(array)][:10])

    def mathematical_operations(self):
        column = self._ask_column("Numeric column: ", numeric=True)
        array = self.data[column].to_numpy(dtype=float)
        number = float(input("Enter a number to apply: "))
        print("Add:     ", (array + number)[:5])
        print("Subtract:", (array - number)[:5])
        print("Multiply:", (array * number)[:5])
        if number != 0:
            print("Divide:  ", (array / number).round(2)[:5])
        if {"Sales", "Profit"} <= set(self.data.columns):
            sales = self.data["Sales"].replace(0, np.nan)
            self.data["ProfitMargin%"] = (self.data["Profit"] / sales * 100).round(2)
            print("New column 'ProfitMargin%' added.")

    def combine_data(self, other_dataframe, method="concat", key=None):
        if method == "concat":
            self.data = pd.concat([self.data, other_dataframe], ignore_index=True)
        elif method == "merge":
            self.data = pd.merge(self.data, other_dataframe, on=key, how="left")
        elif method == "join":
            self.data = self.data.join(other_dataframe.set_index(key),
                                       on=key, rsuffix="_other")
        else:
            raise ValueError("Method must be concat, merge or join.")
        print("Combined. New shape:", self.data.shape)

    def split_data(self):
        column = self._ask_column("Split by column (e.g. Region, Product): ")
        parts = {name: group for name, group in self.data.groupby(column)}
        for name, group in parts.items():
            print(f"\n--- {name} ({len(group)} rows) ---\n{group.head()}")
        return parts

    def search_sort_filter(self):
        print("1. Search\n2. Sort\n3. Filter by region\n4. Filter by date range")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            term = input("Search for (product, region, figure): ").strip()
            mask = self.data.astype(str).apply(
                lambda col: col.str.contains(term, case=False, regex=False))
            result = self.data[mask.any(axis=1)]
        elif choice == "2":
            column = self._ask_column("Sort by column: ")
            ascending = input("Ascending? (y/n): ").strip().lower() == "y"
            result = self.data.sort_values(column, ascending=ascending)
        elif choice == "3":
            region = input("Region: ").strip().lower()
            result = self.data[self.data["Region"].str.lower() == region]
        elif choice == "4":
            start = pd.to_datetime(input("Start date (YYYY-MM-DD): "))
            end = pd.to_datetime(input("End date (YYYY-MM-DD): "))
            result = self.data[self.data["Date"].between(start, end)]
        else:
            print("Invalid choice.")
            return
        print(result.head(20) if not result.empty else "No matching records.")
        print(f"Total matches: {len(result)}")

    # ---------- Analysis ----------
    def aggregate_functions(self):
        columns = self._numeric_columns()
        print(self.data[columns].agg(["sum", "mean", "count", "min", "max"]).round(2))

    def statistical_analysis(self):
        data = self.data[self._numeric_columns()]
        print(data.describe().round(2))
        print("\nStandard deviation:\n", data.std().round(2))
        print("\nVariance:\n", data.var().round(2))
        print("\nPercentiles:\n", data.quantile([0.25, 0.5, 0.75, 0.9]))

    def create_pivot_table(self):
        table = self.data.pivot_table(values="Sales", index="Region",
                                      columns="Product", aggfunc="sum",
                                      fill_value=0)
        print(table)
        return table

    def advanced_operations(self):
        totals = self.data.groupby("Region")["Sales"].sum().sort_values(ascending=False)
        totals = totals.reindex(totals.index).rename("Total Sales")
        print(totals.rename_axis("Sales Region"))
        self.data["RegionAverage"] = self.data.groupby("Region")["Sales"].transform("mean").round(2)
        print("\n", self.data[["Region", "Sales", "RegionAverage"]].head())

    def summarize(self):
        sales = self.data.groupby("Product")["Sales"].sum()
        regions = self.data.groupby("Region")["Sales"].sum()
        lines = [f"Records: {len(self)}",
                 f"Total sales: {self.data['Sales'].sum():,.2f}",
                 f"Best product: {sales.idxmax()} ({sales.max():,.2f})",
                 f"Best region: {regions.idxmax()} ({regions.max():,.2f})"]
        if "Profit" in self.data.columns:
            lines.append(f"Total profit: {self.data['Profit'].sum():,.2f}")
        return "\n".join(lines)

    def export_results(self, file_name):
        self.data.to_csv(file_name, index=False)
        summary_file = os.path.splitext(file_name)[0] + "_summary.txt"
        with open(summary_file, "w", encoding="utf-8") as file:
            file.write(self.summarize())
        print(f"Saved {file_name} and {summary_file}")

    def dataframe_operations(self):
        print("\n== DataFrame Operations ==\n1. NumPy indexing and slicing\n"
              "2. Mathematical operations\n3. Combine with another CSV\n"
              "4. Split data\n5. Search / sort / filter\n6. Aggregate functions\n"
              "7. Pivot table\n8. GroupBy and transform\n9. Summary and export")
        choice = input("Enter your choice: ").strip()
        simple = {"1": self.numpy_operations, "2": self.mathematical_operations,
                  "4": self.split_data, "5": self.search_sort_filter,
                  "6": self.aggregate_functions, "7": self.create_pivot_table,
                  "8": self.advanced_operations}
        if choice in simple:
            simple[choice]()
        elif choice == "3":
            other = pd.read_csv(input("Path of the other CSV: ").strip())
            if "Date" in other.columns:
                other["Date"] = pd.to_datetime(other["Date"], errors="coerce")
            method = input("Method (concat/merge/join): ").strip().lower()
            key = None
            if method in ("merge", "join"):
                key = input("Common key column: ").strip()
            self.combine_data(other, method, key)
        elif choice == "9":
            print(self.summarize())
            name = input("Export file name (blank to skip): ").strip()
            if name:
                self.export_results(name)
        else:
            print("Invalid choice.")

    # ---------- Visualization ----------
    def visualize_data(self):
        print("\n== Data Visualization ==\n1. Bar Plot\n2. Line Plot\n"
              "3. Scatter Plot\n4. Pie Chart\n5. Histogram\n6. Stack Plot\n"
              "7. Heatmap\n8. Box Plot\n9. Dashboard (subplots)")
        choice = input("Enter your choice: ").strip()
        if choice not in [str(n) for n in range(1, 10)]:
            print("Invalid choice.")
            return
        x = y = None
        if choice in ("1", "2", "3"):
            x = self._ask_column("Enter x-axis column name: ")
            y = self._ask_column("Enter y-axis column name: ", numeric=True)
        elif choice == "5":
            x = self._ask_column("Column for histogram: ", numeric=True)

        sns.set_theme(style="whitegrid", palette="deep")
        if choice == "9":
            figure, axes = plt.subplots(2, 2, figsize=(12, 9))
            for kind, ax in zip(("1", "4", "5", "8"), axes.flat):
                self._draw(kind, ax, "Product", "Sales")
        else:
            figure, ax = plt.subplots(figsize=(9, 6))
            self._draw(choice, ax, x, y)
        figure.tight_layout()
        self.last_figure = figure
        plt.show()
        print("Plot displayed successfully!")

    def _draw(self, kind, ax, x, y):
        data = self.data
        if kind == "1":
            data.groupby(x)[y].sum().plot.bar(ax=ax, label=f"Total {y}")
            ax.set(title=f"Total {y} by {x}", xlabel=x, ylabel=y)
            ax.legend()
        elif kind in ("2", "3"):
            ordered = data.sort_values(x)
            if kind == "2":
                grouped = ordered.groupby(x)[y].sum()
                ax.plot(grouped.index, grouped.values, marker="o", label=y)
                ax.tick_params(axis="x", rotation=45)
            else:
                ax.scatter(ordered[x], ordered[y], label=f"{y} vs {x}")
            ax.set(title=f"{y} vs {x}", xlabel=x, ylabel=y)
            ax.legend()
        elif kind == "4":
            totals = data.groupby("Product")["Sales"].sum()
            ax.pie(totals, labels=totals.index, autopct="%1.1f%%")
            ax.legend(totals.index, loc="upper left", bbox_to_anchor=(1, 1))
            ax.set_title("Sales Share by Product")
        elif kind == "5":
            column = x if x in data.select_dtypes("number") else y
            ax.hist(data[column].dropna(), bins=15, edgecolor="black", label=column)
            ax.set(title=f"Distribution of {column}", xlabel=column, ylabel="Frequency")
            ax.legend()
        elif kind == "6":
            table = data.pivot_table(values="Sales", index="Year",
                                     columns="Region", aggfunc="sum", fill_value=0)
            ax.stackplot(table.index, table.T.values, labels=table.columns)
            ax.set(title="Yearly Sales by Region", xlabel="Year", ylabel="Sales")
            ax.set_xticks(table.index)
            ax.legend(loc="upper left")
        elif kind == "7":
            sns.heatmap(data[self._numeric_columns() + ["Year"]].corr(),
                        annot=True, cmap="coolwarm", ax=ax)
            ax.set_title("Correlation Heatmap")
        elif kind == "8":
            sns.boxplot(data=data, x="Region", y="Sales", hue="Region", ax=ax)
            ax.set_title("Sales Distribution by Region")

    def save_visualization(self):
        if self.last_figure is None:
            print("Create a plot first (option 6).")
            return
        name = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip()
        if not name.lower().endswith((".png", ".jpg", ".jpeg")):
            name += ".png"
        self.last_figure.savefig(name, dpi=150, bbox_inches="tight")
        print(f"Visualization saved as {name} successfully!")


class InteractiveSalesAnalyzer(SalesDataAnalyzer):
    """Inheritance: adds the menu and overrides load_data."""

    def load_data(self, file_path):
        super().load_data(file_path)
        if self.data is not None:
            print(f"{len(self)} records available.")

    def run(self):
        actions = {"2": self.explore_data, "3": self.dataframe_operations,
                   "4": self.clean_data, "5": self.statistical_analysis,
                   "6": self.visualize_data, "7": self.save_visualization}
        while True:
            print("\n========== Data Analysis & Visualization Program ==========\n"
                  "Please select an option:\n1. Load Dataset\n2. Explore Data\n"
                  "3. Perform DataFrame Operations\n4. Handle Missing Data\n"
                  "5. Generate Descriptive Statistics\n6. Data Visualization\n"
                  "7. Save Visualization\n8. Exit\n" + "=" * 59)
            choice = input("Enter your choice: ").strip()
            if choice == "8":
                print("Exiting the program. Goodbye!")
                break
            try:
                if choice == "1":
                    print("\n== Load Dataset ==")
                    path = input("Enter the path of the dataset (CSV file): ").strip()
                    self.load_data(path)
                elif choice not in actions:
                    print("Invalid choice. Please enter 1-8.")
                elif choice == "7" or self._ready():
                    actions[choice]()
            except (ValueError, KeyError, TypeError, AttributeError, OSError) as error:
                print(f"Error: {error}")


if __name__ == "__main__":
    if not os.path.exists("data/sales_data.csv"):
        create_sample_data("data/sales_data.csv")
    InteractiveSalesAnalyzer().run()
