# AccuKnox – AI Security Engineer Assignment

## Overview

This repository contains my solutions for Assignment 1 of the AccuKnox AI Security Engineer evaluation process.

The assignment focuses on Python programming, REST API integration, data processing, data visualization, CSV file handling, and SQLite database operations.

## Technologies Used

- Python
- SQLite3
- CSV
- REST APIs
- Matplotlib
- JSON

## Assignment 1 – Problem Statements

### Problem 1: API Data Retrieval and Storage

**Objective:** Retrieve book information from an external REST API, store the data in a local SQLite database, and display the retrieved records.

**Implementation:**
- Connected to a REST API to retrieve book information in JSON format.
- Extracted relevant attributes such as book title, author, and publication year.
- Stored the retrieved information in an SQLite database.
- Retrieved and displayed the stored records.

### Problem 2: Data Processing and Visualization

**Objective:** Fetch student test-score data from an API, calculate the average score, and visualize the results using a bar chart.

**Implementation:**
- Retrieved student score information from the API.
- Processed the retrieved dataset.
- Calculated the average student score.
- Generated a bar chart to visualize student performance.

### Problem 3: CSV Data Import to SQLite

**Objective:** Read user information from a CSV file and insert the records into an SQLite database.

**Implementation:**
- Created a CSV file named `users.csv` containing 30 user records.
- Used Python's CSV module to read the input data.
- Created a users table in SQLite.
- Inserted the user names and email addresses into the database.
- Retrieved and displayed the inserted records.

## Project Structure

```text
AccuKnox-AI-Security-Assignment/
│
├── Assignment_1/
│   ├── problem1_books_api.py
│   ├── problem2_student_scores.py
│   ├── problem3_csv_sqlite.py
│   ├── users.csv
│   └── student_scores.png
│
└── README.md
```

*Note: Update the filenames above if your actual files use different names.*

## How to Run

### Prerequisites

- Python 3.x
- Required Python libraries

### Execution

Navigate to the Assignment_1 directory and execute the required Python scripts:

```bash
python problem1_books_api.py
python problem2_student_scores.py
python problem3_csv_sqlite.py
```

Install any required external libraries before execution.

## Expected Outcomes

- Book information retrieved from an API and stored in SQLite.
- Student scores processed, average calculated, and visualized through a bar chart.
- 30 user records imported from CSV into an SQLite database.

## Author

**Harika Boddu**

B.Tech – Electronics and Computer Engineering  
SRM Institute of Science and Technology

**Purpose:** Technical Assignment Submission – AccuKnox AI Security Engineer.