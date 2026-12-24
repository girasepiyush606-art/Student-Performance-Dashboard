"""
Student Performance Dashboard
-----------------------------
A beginner-friendly Streamlit web app that reads student marks from a CSV file,
calculates summary statistics with Pandas, and displays interactive charts and tables.
"""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# -----------------------------------------------------------------------------
# 1. Page Configuration & Basic Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide",
)

# Subtle custom CSS to give the header and metric cards a clean, modern look.
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        div[data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 16px 20px;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
        }
        div[data-testid="stMetricLabel"] {
            font-size: 0.9rem;
            color: #475569;
        }
        div[data-testid="stMetricValue"] {
            font-size: 1.75rem;
            font-weight: 700;
            color: #0F172A;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Constants make the passing rule easy to find and change.
PASS_MARK = 40
SUBJECT_COLUMNS = ["Math", "Science", "English"]
DATA_FILE = Path(__file__).parent / "students.csv"


# -----------------------------------------------------------------------------
# 2. Helper Functions
# -----------------------------------------------------------------------------
def assign_grade(average_marks: float) -> str:
    """Return a letter grade based on a student's average marks (out of 100)."""
    if average_marks >= 90:
        return "A+"
    elif average_marks >= 80:
        return "A"
    elif average_marks >= 70:
        return "B"
    elif average_marks >= 60:
        return "C"
    elif average_marks >= PASS_MARK:
        return "D"
    return "F"


def generate_student_id(df: pd.DataFrame) -> str:
    """Create the next Student ID, such as S011, based on existing IDs."""
    numbers = (
        df["Student ID"]
        .astype(str)
        .str.extract(r"(\d+)")[0]
        .dropna()
        .astype(int)
    )
    next_num = int(numbers.max()) + 1 if not numbers.empty else 1
    return f"S{next_num:03d}"


def save_new_student(name: str, math: int, science: int, english: int) -> str:
    """Append a new student row to students.csv and return the new Student ID."""
    # Read only the raw CSV columns so calculated columns are not saved to the file.
    raw_df = pd.read_csv(DATA_FILE)
    new_id = generate_student_id(raw_df)

    new_row = pd.DataFrame(
        [
            {
                "Student ID": new_id,
                "Name": name,
                "Math": int(math),
                "Science": int(science),
                "English": int(english),
            }
        ]
    )

    updated_df = pd.concat([raw_df, new_row], ignore_index=True)
    updated_df.to_csv(DATA_FILE, index=False)

    # Clear cached data so the dashboard immediately reads the new student.
    st.cache_data.clear()
    return new_id


@st.cache_data
def load_student_data(csv_path: Path, last_modified: float) -> pd.DataFrame:
    """Read student data from CSV and calculate totals, averages, grades, and results."""
    # last_modified ensures Streamlit reloads automatically if students.csv changes.
    df = pd.read_csv(csv_path)

    # Calculate each student's total and average marks across all subjects.
    df["Total Marks"] = df[SUBJECT_COLUMNS].sum(axis=1)
    df["Average Marks"] = df[SUBJECT_COLUMNS].mean(axis=1).round(1)

    # Mark each student as Pass or Fail and assign a letter grade.
    df["Result"] = df["Average Marks"].apply(
        lambda score: "Pass" if score >= PASS_MARK else "Fail"
    )
    df["Grade"] = df["Average Marks"].apply(assign_grade)

    return df


# -----------------------------------------------------------------------------
# 3. Load Data & Sidebar Controls
# -----------------------------------------------------------------------------
students_df = load_student_data(DATA_FILE, DATA_FILE.stat().st_mtime)

st.sidebar.header("Filter Students")
selected_result = st.sidebar.radio(
    "Result Status",
    options=["All", "Pass", "Fail"],
    horizontal=True,
)
search_query = st.sidebar.text_input(
    "Search by Name",
    placeholder="Type a student name...",
).strip()

st.sidebar.divider()

# Form to add a new student record directly from the dashboard.
with st.sidebar.expander("➕ Add New Student", expanded=True):
    with st.form("add_student_form", clear_on_submit=True):
        new_name = st.text_input("Student Name", placeholder="e.g. Riya Sharma")
        new_math = st.number_input("Math Marks", min_value=0, max_value=100, value=75, step=1)
        new_science = st.number_input("Science Marks", min_value=0, max_value=100, value=75, step=1)
        new_english = st.number_input("English Marks", min_value=0, max_value=100, value=75, step=1)
        submitted = st.form_submit_button("Add Student", width="stretch", type="primary")

    if submitted:
        cleaned_name = new_name.strip()
        if not cleaned_name:
            st.error("Please enter a student name.")
        else:
            added_id = save_new_student(cleaned_name, new_math, new_science, new_english)
            st.session_state["last_added_msg"] = f"Added **{cleaned_name}** (`{added_id}`)!"
            st.rerun()

if "last_added_msg" in st.session_state:
    st.sidebar.success(st.session_state.pop("last_added_msg"))

st.sidebar.info(
    f"**Passing Rule**\n\nA student passes when their average marks are **{PASS_MARK} or higher** out of 100."
)

# Apply the sidebar filters to a copy of the DataFrame.
filtered_df = students_df.copy()

if selected_result != "All":
    filtered_df = filtered_df[filtered_df["Result"] == selected_result]

if search_query:
    filtered_df = filtered_df[
        filtered_df["Name"].str.contains(search_query, case=False, na=False)
    ]

# -----------------------------------------------------------------------------
# 4. Dashboard Title
# -----------------------------------------------------------------------------
st.title("🎓 Student Performance Dashboard")
st.caption(
    "A simple overview of student marks, averages, pass/fail counts, and individual details."
)

# Show a friendly message if no students match the chosen filters.
if filtered_df.empty:
    st.info("No students match your current filter. Try clearing the search or choosing 'All'.")
    st.stop()

# -----------------------------------------------------------------------------
# 5. Summary KPI Metrics Row
# -----------------------------------------------------------------------------
total_students = len(filtered_df)
average_marks = filtered_df["Average Marks"].mean()
top_student = filtered_df.loc[filtered_df["Average Marks"].idxmax()]
highest_marks = top_student["Average Marks"]
pass_count = int((filtered_df["Result"] == "Pass").sum())
fail_count = int((filtered_df["Result"] == "Fail").sum())
pass_rate = (pass_count / total_students) * 100

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Students",
        value=total_students,
        delta=f"of {len(students_df)} total",
        delta_color="off",
        delta_arrow="off",
    )

with col2:
    st.metric(
        label="Average Marks",
        value=f"{average_marks:.1f}",
        delta="out of 100",
        delta_color="off",
        delta_arrow="off",
    )

with col3:
    st.metric(
        label="Highest Marks",
        value=f"{highest_marks:.1f}",
        delta=top_student["Name"],
        delta_color="normal",
        delta_arrow="off",
    )

with col4:
    st.metric(
        label="Pass / Fail Count",
        value=f"{pass_count} / {fail_count}",
        delta=f"{pass_rate:.0f}% pass rate",
        delta_color="normal" if pass_rate >= 50 else "inverse",
        delta_arrow="off",
    )

st.write("")  # Small vertical spacing

# -----------------------------------------------------------------------------
# 6. Charts Section
# -----------------------------------------------------------------------------
chart_left, chart_right = st.columns([2, 1], gap="medium")

with chart_left:
    st.subheader("Student Marks Bar Chart")

    # Sort students from highest to lowest marks for easier comparison.
    bars = (
        alt.Chart(filtered_df)
        .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
        .encode(
            x=alt.X(
                "Name:N",
                sort="-y",
                title="Student",
                axis=alt.Axis(labelAngle=-35, labelOverlap=False, labelLimit=120),
            ),
            y=alt.Y("Average Marks:Q", scale=alt.Scale(domain=[0, 100]), title="Average Marks"),
            color=alt.Color(
                "Result:N",
                scale=alt.Scale(domain=["Pass", "Fail"], range=["#16A34A", "#DC2626"]),
                legend=alt.Legend(title="Result", orient="top"),
            ),
            tooltip=[
                alt.Tooltip("Student ID:N"),
                alt.Tooltip("Name:N"),
                alt.Tooltip("Math:Q"),
                alt.Tooltip("Science:Q"),
                alt.Tooltip("English:Q"),
                alt.Tooltip("Average Marks:Q", format=".1f"),
                alt.Tooltip("Grade:N"),
                alt.Tooltip("Result:N"),
            ],
        )
    )

    # Dashed horizontal line showing the passing mark (40).
    pass_line = (
        alt.Chart(pd.DataFrame({"Pass Mark": [PASS_MARK]}))
        .mark_rule(color="#64748B", strokeDash=[6, 4], strokeWidth=2)
        .encode(y="Pass Mark:Q")
    )

    marks_chart = (bars + pass_line).properties(height=360)
    st.altair_chart(marks_chart, width="stretch")

with chart_right:
    st.subheader("Average by Subject")

    subject_avg_df = pd.DataFrame(
        {
            "Subject": SUBJECT_COLUMNS,
            "Average": [filtered_df[col].mean().round(1) for col in SUBJECT_COLUMNS],
        }
    )

    subject_bars = (
        alt.Chart(subject_avg_df)
        .mark_bar(color="#2563EB", cornerRadiusTopLeft=6, cornerRadiusTopRight=6, size=48)
        .encode(
            x=alt.X(
                "Subject:N",
                sort=SUBJECT_COLUMNS,
                title=None,
                axis=alt.Axis(labelAngle=0, labelOverlap=False),
            ),
            y=alt.Y("Average:Q", scale=alt.Scale(domain=[0, 100]), title="Average Marks"),
            tooltip=["Subject:N", alt.Tooltip("Average:Q", format=".1f")],
        )
    )

    subject_labels = subject_bars.mark_text(dy=-8, fontWeight="bold", color="#0F172A").encode(
        text=alt.Text("Average:Q", format=".1f")
    )

    subject_chart = (subject_bars + subject_labels).properties(height=360)
    st.altair_chart(subject_chart, width="stretch")

# -----------------------------------------------------------------------------
# 7. Student Details Table
# -----------------------------------------------------------------------------
table_header, table_action = st.columns([3, 1])

with table_header:
    st.subheader("Student Details")

with table_action:
    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download CSV",
        data=csv_bytes,
        file_name="student_performance.csv",
        mime="text/csv",
        width="stretch",
    )

display_columns = [
    "Student ID",
    "Name",
    "Math",
    "Science",
    "English",
    "Total Marks",
    "Average Marks",
    "Grade",
    "Result",
]

st.dataframe(
    filtered_df[display_columns].sort_values(by="Average Marks", ascending=False),
    hide_index=True,
    width="stretch",
    column_config={
        "Total Marks": st.column_config.NumberColumn("Total (300)", format="%d"),
        "Average Marks": st.column_config.ProgressColumn(
            "Average (100)",
            format="%.1f",
            min_value=0,
            max_value=100,
        ),
    },
)
