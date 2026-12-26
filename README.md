# Student Performance Dashboard

## Introduction

The Student Performance Dashboard is a mini project developed using Python. The main purpose of this project is to store student marks, calculate their academic performance and display the results in an easy-to-understand format.

I developed this project to improve my knowledge of Python programming, Pandas and Streamlit. It also helped me understand how Python can be used to create simple web-based applications.

## Technologies Used

- **Python:** Main programming language.
- **Streamlit:** Used to create the dashboard interface.
- **Pandas:** Used for reading, managing and calculating student data.
- **CSV:** Used to store student records.
- **Altair:** Used for creating charts.

## Project Features

1. Display the total number of students.
2. Calculate the average marks of students.
3. Find the highest marks and the top-performing student.
4. Display the number of students who passed and failed.
5. Show student marks using a bar chart.
6. Display average marks for each subject.
7. View student details in a table.
8. Search students by their names.
9. Filter students according to Pass and Fail results.
10. Add new student records using a form.
11. Download student records in CSV format.

## Project Structure

```text
Student_Performance_Dashboard/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── students.csv
├── requirements.txt
└── README.md
```

## How the Project Works

First, the application reads student information from the `students.csv` file using Pandas.

After loading the data, Python calculates the total marks and average marks of each student. Based on the average marks, the application displays the student's result as Pass or Fail.

The dashboard also displays student performance through charts and tables. Users can search for students, filter their results and add new student records.

Whenever a new student is added, the information is saved in the CSV file.

## Installation and Setup

### Step 1: Download or open the project

Open the project folder in VS Code or any Python editor.

### Step 2: Install the required libraries

Open the terminal and execute:

```bash
pip install -r requirements.txt
```

### Step 3: Run the application

Execute the following command:

```bash
streamlit run app.py
```

### Step 4: Open the dashboard

After running the command, the dashboard will open in your browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

## Passing Criteria

The passing marks are set to 40.

- Average marks 40 or above: Pass
- Average marks below 40: Fail

The passing criteria can be changed in the Python source code.

## Learning Outcomes

While developing this project, I learned:

- How to use Python for a practical application.
- How to read and write CSV files.
- How to work with Pandas DataFrames.
- How to perform calculations using Python.
- How to create a basic web application using Streamlit.
- How to display data using charts and tables.
- How to take user input through forms.

## Conclusion

This project helped me understand the practical use of Python programming. I learned how to manage student records, calculate marks and display student performance using a simple dashboard.

It is a basic project, but it gave me a good understanding of Python, Pandas and Streamlit.

## Future Improvements

In the future, I would like to improve this project by adding:

- Student login system.
- Database connectivity using MySQL.
- Individual student performance reports.
- Attendance management.
- Export reports in PDF format.

---

**Project:** Student Performance Dashboard

**Project Type:** Python Mini Project

**Developed By:** Piyush Girase

**Course:** MCA First Year

## Try Customizing It!

- Change `PASS_MARK = 40` in `app.py` to test a different passing threshold.
- Edit `students.csv` in Excel, Notepad, or VS Code to add more students and refresh the browser.
