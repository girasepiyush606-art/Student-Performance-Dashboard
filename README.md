# 🎓 Student Performance Dashboard

A beginner-friendly Python mini project built with **Streamlit** and **Pandas** to visualize and explore student marks in a clean, modern web dashboard.

## Features

- **Summary KPI cards:** Total students, average marks, highest marks (with top student name), and pass/fail count with pass rate.
- **Student Marks Bar Chart:** Color-coded bar chart (green for Pass, red for Fail) with a dashed passing line at 40 marks and interactive hover tooltips.
- **Average by Subject Chart:** Quick comparison of class averages in Math, Science, and English.
- **Student Details Table:** Sortable table with a visual progress bar for average marks and a **Download CSV** button.
- **Add New Student Form:** Add new student records directly from the sidebar — automatically generates the next `Student ID`, saves to `students.csv`, and refreshes every chart and metric instantly.
- **Sidebar Filters:** Filter by **All / Pass / Fail** and search by student name.
- **Sample Data:** Ready-to-use dataset for 10 students in `students.csv`.

## Project Files

```text
student-performance-dashboard/
├── .streamlit/
│   └── config.toml      # Light theme colors and font settings
├── app.py               # Main Streamlit dashboard application
├── students.csv         # Sample data for 10 students
├── requirements.txt     # Required Python libraries
└── README.md            # Project guide and instructions
```

## How to Run the Project

### 1. Open a terminal inside the project folder

```powershell
cd C:\Users\IMRD\.gemini\antigravity\scratch\student-performance-dashboard
```

### 2. Install required libraries (one-time setup)

```powershell
python -m pip install -r requirements.txt
```

### 3. Start the dashboard

```powershell
python -m streamlit run app.py
```

Your browser will automatically open the dashboard at `http://localhost:8501`.

Press `Ctrl + C` in the terminal whenever you want to stop the app.

## How the Code Works (Beginner Guide)

1. **Data (`students.csv`)**: Stores 10 students with their `Student ID`, `Name`, `Math`, `Science`, and `English` marks.
2. **Loading & Calculations (`load_student_data` in `app.py`)**: Uses Pandas (`pd.read_csv`) to read the CSV file and adds `Total Marks`, `Average Marks`, `Result` (`Pass` if average >= 40, else `Fail`), and `Grade` (`A+`, `A`, `B`, `C`, `D`, `F`).
3. **Add New Student Form (`st.form`)**: Collects a student's name and marks for Math, Science, and English, validates the name, generates the next ID (like `S011`), appends the row to `students.csv`, and refreshes the dashboard automatically.
4. **Filtering**: The sidebar controls update `filtered_df` so every metric, chart, and table responds instantly when you search or filter.
5. **Metrics (`st.metric`)**: Shows the 4 key numbers across the top of the page.
6. **Charts (`st.altair_chart`)**: Draws the student marks bar chart and subject averages chart. Altair is included automatically with Streamlit.
7. **Table (`st.dataframe`)**: Displays all student details with a progress bar column for `Average Marks`.

## Try Customizing It!

- Change `PASS_MARK = 40` in `app.py` to test a different passing threshold.
- Edit `students.csv` in Excel, Notepad, or VS Code to add more students and refresh the browser.
