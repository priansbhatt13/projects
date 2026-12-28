# projects
RW projects
# Project 1 
We are making pattern of stars * in hollow square form.
Fundamental booster;
i have created project based upon data collection and display its output and memory type 
# Logic Box 

A simple Python project that generates patterns and analyzes number ranges from the terminal.

 Features
- Print triangle and pyramid-style patterns
- Analyze numbers in a chosen range
- Check whether each number is even or odd
- Calculate the sum of numbers in the range

 Run it
```bash
python "Logic Box.py"
```

 Menu options
1. Generate a pattern
2. Analyze a range of numbers
3. Exit

 Example
```text
Select an option:
1. Generate a pattern
2. Analyze a Range of Numbers
3. Exit
```
# Insta User Checker 

This folder contains a few small Python scripts for learning basic programming concepts such as input/output, lists, dictionaries, and logic checks.

 Included
- `instauser.py` — stores sample user data and checks whether a username already exists
- `Logic Box.py` — generates patterns and analyzes number ranges
- Other scripts — small exercises for palindromes, sets, dictionaries, and list operations

 Run a script
```bash
python "instauser.py"
```

These are simple practice files, not a full application.
# Student Data Organizer (PR. 3 – Collection Manipulator)
A menu-driven Python console program that manages student records using
strings, collections, mutability/immutability, type casting and `del`.
How to run
```bash
python3 student_data_organizer.py
```
Requires Python 3.6+ (no external packages).
Menu
Option	What it does
1	Add Student	Prompts for ID, name, age, grade, date of birth, subjects
2	Display All Students	Prints every record in a formatted line
3	Update Student Information	Edit name, age, grade or subjects of a student by ID
4	Delete Student	Removes a record by ID using `del`
5	Display Subjects Offered	Shows unique subjects across all students (via a set)
6	Exit	Thank-you message and quit
Where each requirement is met
Requirement	Implementation
f-strings	`display_all_students` (record lines)
`.format()`	`delete_student`, subject total in `display_subjects_offered`
`%` formatting	`update_student` confirmation, numbered subject list
String manipulation	`strip()`, `title()`, `split(",")`, `", ".join(...)`
List	`students` holds all records; subjects per student are a list; `append`, reassignment and `del students[index]` show mutability
Tuple	`identity = (student_id, dob)` — option 3 → 5 tries to change it and shows the `TypeError`
Set	`parse_subjects` removes duplicates; `display_subjects_offered` builds a set of all subjects
Dictionary	Each record is `{student_id: {"name", "age", "grade", "subjects", "identity"}}`
Type casting	`int()` on ID, age and menu choices (with error handling)
`del` keyword	`del students[index]` in `delete_student`
Data structure
```python
students = [
    {101: {"name": "Alice", "age": 20, "grade": "B+",
           "subjects": ["Math", "Science", "English"],
           "identity": (101, "2002-05-14")}},
    ...
]
```
Assumptions
Record shape – each entry in the main list is a one-item dictionary
`{student_id: info}`, so student IDs are the dictionary keys as required.
The ID/date-of-birth tuple is stored inside `info` under `"identity"`.
Student ID is a positive whole number and must be unique; duplicates are rejected.
Age is entered separately from the date of birth (as in the example)
and must be a whole number from 1 to 120. It is mutable because it changes over time.
Grade is free text (e.g., `B+`, `A`, `90`) and is stored as entered.
Date of birth must be `YYYY-MM-DD`, a real date, and not in the future.
Names and subjects are trimmed and title-cased (`alice` → `Alice`,
`math` and `Math` count as the same subject). Subjects keep the order they were typed.
Subject set – subjects are de-duplicated with a set when entered; "Display
Subjects Offered" rebuilds the set from current records, so deleting a student
also removes subjects that nobody else takes. Subjects are shown alphabetically.
Immutable data – student ID and date of birth cannot be edited. Choosing
that option demonstrates the tuple's immutability rather than changing the data.
Updating subjects supports adding, removing, or replacing all subjects.
Storage – data lives in memory only and is lost when the program exits.
Invalid input (letters instead of numbers, empty fields, bad dates) re-prompts
instead of crashing; Ctrl+C / Ctrl+D exits cleanly.
Sample session

# Personal Fitness Tracker Dashboard
A basic Python project to record fitness activities, calculate simple fitness information, and show charts.
Files
`fitness_tracker.py` - Python program.
`fitness_activities.csv` - sample fitness data.
`README.md` - project details and sample output.
Requirements
Install Python and run this command to install the required libraries:
```bash
pip install pandas numpy matplotlib seaborn
```
Run the program
```bash
python fitness_tracker.py
```
Use the menu to add an activity, calculate metrics, filter activities, generate a report, or show charts. Enter duration and calories as positive numbers. New activities are saved in the CSV file.
Charts
The program displays the four charts required for the project:
Bar chart - time spent on each activity type.
Line graph - calories burned over time.
Pie chart - percentage distribution of activities.
Heatmap - correlation between duration and calories burned.
Sample output
This is the report output using the sample `fitness_activities.csv` file:
```text
--- Fitness Report ---

--- Fitness Metrics ---
Total activities: 10
Total calories burned: 2240
Average duration: 37.0 minutes
Average daily calories: 224.0

Activity frequency:
Activity Type
Running    3
Yoga       2
Cycling    2
Walking    2
Gym        1
Percentage change from first to last day: 33.33 %

Total time spent on each activity:
Activity Type
Cycling    75
Gym        50
Running    95
Walking    80
Yoga       70

Average calories per minute: 6.22
```
Python concepts used
Control structures and list: loops, if conditions, input checking, and a list of activity examples.
OOP: the `FitnessTracker` class has methods to log activities, calculate metrics, filter activities, and generate a report.
NumPy: used for totals, averages, and percentage change.
Pandas: used to read, save, group, and filter the CSV data.
Matplotlib and Seaborn: used to display the bar chart, line graph, pie chart, and heatmap.
# Modular-Utility Toolkit 🐍

📌 Project Overview

The Multi-Utility Toolkit is a menu-driven Python application that integrates multiple standard Python modules and custom packages into one program.

It demonstrates Python modular programming, package creation, code reusability, and practical applications of built-in modules.

🚀 Features

1. Date and Time Operations

- Display current date and time.
- Calculate the difference between two dates.
- Format dates using "strftime()".
- Stopwatch functionality.
- Countdown timer.

2. Mathematical Operations

- Calculate factorials.
- Calculate compound interest.
- Perform trigonometric calculations.
- Calculate areas of geometric shapes.

3. Random Data Generation

- Generate random numbers.
- Generate random lists.
- Create random passwords.
- Generate random OTPs.

4. Unique Identifier Generation

- Generate unique identifiers using UUID4.
- Create unique IDs for files, records, and sessions.

5. Custom File Operations

- Create new files.
- Write data into files.
- Read file contents.
- Append data to existing files.

6. Dynamic Module Exploration

- Explore module attributes using Python's "dir()" function.
- Inspect built-in and custom modules dynamically.

🛠️ Technologies Used

- Python 3
- datetime
- time
- math
- random
- uuid
- secrets
- string
- pathlib

📂 Project Structure

Modular-Utility-Toolkit/
│
├── main.py
│
├── utility_toolkit/
│   ├── __init__.py
│   ├── datetime_tools.py
│   ├── math_tools.py
│   ├── random_tools.py
│   ├── uuid_tools.py
│   └── file_tools.py
│
└── README.md

⚙️ Installation and Execution

Step 1: Clone the Repository

git clone https://github.com/YOUR-USERNAME/Modular-Utility-Toolkit.git

Step 2: Navigate to the Project Directory

cd Modular-Utility-Toolkit

Step 3: Run the Application

python main.py

No external Python packages are required.

💻 Main Menu

The application provides the following menu options:

1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit

🎯 Learning Objectives

This project demonstrates:

- Python modular programming.
- Creating custom modules and packages.
- Using built-in Python libraries.
- Implementing reusable functions.
- Understanding "__init__.py".
- Using "__name__" and "__main__".
- Performing file handling operations.
- Building menu-driven console applications.

📦 Project Deliverables

- Python source code with a menu-driven interface.
- Custom modules and packages.
- Example outputs of toolkit operations.
- 
# NUMPY ANALYZER

A menu-driven Python program for working with 1D, 2D and 3D NumPy arrays.

HOW TO RUN
pip install numpy
python numpy_analyzer.py

PROJECT FILES
numpy_analyzer.py - source code
requirements.txt - required library
README.md - documentation

MENU
1. Create a NumPy Array (then index or slice it)
2. Perform Mathematical Operations
3. Combine or Split Arrays
4. Search, Sort, or Filter Arrays
5. Compute Aggregates and Statistics
6. Exit

FEATURES
- Create, index and slice arrays
- Add, subtract, multiply, divide
- Dot product and matrix multiplication
- Combine and split arrays
- Search, sort and filter
- Sum, mean, median, standard deviation, variance
- Minimum, maximum, percentile, correlation

EXAMPLE
Array type: 2D, 2 rows, 3 columns
Elements: 10 20 30 40 50 60
Output:
[[10 20 30]
 [40 50 60]]

OOP CONCEPTS
Class: DataAnalytics
Constructor: __init__
Encapsulation: private __array
Private method: __make_same_shape
Class method: from_values
Static method: read_numbers

ERROR HANDLING
Invalid input, such as letters instead of numbers, shows an error message instead of stopping the program.

ASSUMPTIONS
- Indexes start at 0, and the end of a slice is not included.
- An array must be created before using other options.
- Combining and splitting work along the first axis.
- Sorting works along the last axis (each row separately).
- Dot product and matrix multiplication need 2D arrays.
- Standard deviation and variance are population versions.
- Correlation compares the two arrays after flattening them.

# Sales Data Analyzer

Project Description

Sales Data Analyzer is a Python-based project designed to analyze sales data using Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn.

The project provides a menu-driven interface that allows users to load, process, analyze, visualize, and export sales data.

Features

1. Data Loading
   
   - Load sales data from CSV files.
   - Automatically generate a sample dataset if one does not exist.

2. Data Analysis
   
   - Perform basic statistical analysis.
   - Calculate mean, median, sum, and other statistical values.
   - Explore sales trends and patterns.

3. NumPy Operations
   
   - Perform numerical calculations.
   - Combine and split arrays.
   - Filter numerical data.

4. Pandas Operations
   
   - Filter and manipulate datasets.
   - Create pivot tables.
   - Combine and split datasets.
   - Export processed data.

5. Data Visualization
   
   - Generate charts and graphs.
   - Create heatmaps.
   - Generate box plots.
   - Display subplot dashboards.

6. Data Export
   
   - Export analyzed data into supported file formats.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

Installation

Install the required Python libraries:

pip install pandas numpy matplotlib seaborn

How to Run

1. Download or clone this repository.
2. Open the project folder.
3. Run the following command:

python sales_data_analyzer.py

4. Follow the menu instructions.
5. At Option 1, enter:

data/sales_data.csv

The program will automatically create a sample dataset if the specified file does not exist.

Project Structure

Sales-Data-Analyzer/
│
├── sales_data_analyzer.py
├── README.md
│
└── data/
    └── sales_data.csv

Jupyter Notebook

The complete Python program can also be executed in Jupyter Notebook by copying the code into a notebook cell and running it.

Notes

- The project uses synthetic sample sales data.
- Heatmap, Box Plot, and Subplot Dashboard visualizations are available under Option 6.
- The program is menu-driven and designed for interactive use.

# Stock Market Analysis

Project Description

Stock Market Analysis is a Python-based project designed to analyze historical stock market data and identify trends and patterns in stock prices over time.

The project uses historical stock data from Yahoo Finance to calculate technical indicators, analyze trading volume, and visualize stock market performance.

Features

1. Historical Stock Data
   
   - Download historical stock data using Yahoo Finance.
   - Load stock data from CSV files.
   - Support different stock tickers, periods, and intervals.

2. Statistical Analysis
   
   - Calculate mean, median, maximum, and minimum stock prices.
   - Display descriptive statistics.
   - Calculate overall stock returns.

3. Technical Indicators
   
   - Calculate 20-day Simple Moving Average (SMA).
   - Calculate 50-day Simple Moving Average (SMA).
   - Calculate daily percentage returns.
   - Calculate rolling volatility.
   - Calculate cumulative returns.

4. Data Visualization
   
   - Stock closing price charts.
   - Moving average comparison charts.
   - Trading volume charts.
   - Daily returns charts.
   - Stock analysis dashboard.
   - Correlation heatmap.

5. Trend Analysis
   
   - Compare 20-day and 50-day moving averages.
   - Analyze recent stock price momentum.
   - Identify historical price patterns.

6. Data Export
   
   - Export analyzed stock data and technical indicators to CSV.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- yfinance
- Yahoo Finance

Installation

Install the required Python libraries:

pip install yfinance pandas numpy matplotlib seaborn

How to Run

Run the following command in your terminal:

python stock_market_analysis.py

How to Use

1. Run the Python program.
2. Select Option 1 to download historical stock data from Yahoo Finance.
3. Enter a stock ticker.

Examples:

AAPL
MSFT
GOOGL
RELIANCE.NS
TCS.NS

4. Select the required historical period and interval.
5. Use the menu options to analyze stock prices, calculate indicators, and generate visualizations.
6. Export the results using Option 11.

Alternatively, select Option 2 to load an existing CSV dataset.

Project Structure

Stock-Market-Analysis/
│
├── stock_market_analysis.py
├── README.md
│
├── data/
│   └── stock_data.csv
│
└── output/
    ├── price_moving_averages.png
    ├── trading_volume.png
    ├── daily_returns.png
    ├── stock_dashboard.png
    ├── correlation_heatmap.png
    └── stock_analysis_results.csv

Note: The data and output files are generated when the program is used.

Assumptions

- Historical stock prices are obtained from Yahoo Finance.
- An active internet connection is required to download stock data.
- Users can alternatively provide their own historical stock CSV dataset.
- The closing price is used for calculating moving averages and returns.
- The 20-day and 50-day moving averages are used as technical indicators.
- Missing volume data is handled without stopping the analysis.
- Historical market data does not guarantee future stock performance.

Limitations

- Data availability depends on Yahoo Finance.
- Some stock tickers may not be supported.
- Technical indicators are based on historical data.
- The project does not provide guaranteed buy or sell recommendations.

Purpose

This project is developed for educational purposes to demonstrate Python programming, data analysis, numerical calculations, and data visualization using historical stock market data.

Author

Created as a Python Stock Market Data Analysis Project.

Disclaimer

This project is intended for educational and analytical purposes only. It is not financial or investment advice.
