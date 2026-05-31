
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Smart Campus Dashboard",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "students" not in st.session_state:
    st.session_state.students = []

if "enrollments" not in st.session_state:
    st.session_state.enrollments = {}

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🎓 Smart Campus")
menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Student Registration",
        "Course Enrollment",
        "Student Records",
        "Sorting & Searching",
        "Fee Calculator",
        "File Handling",
        "Directory Scanner",
        "Performance Analytics"
    ]
)

# -----------------------------
# Grade Function
# -----------------------------
def evaluate_grade(score):
    if score >= 90:
        return "A", "Excellent"
    elif score >= 75:
        return "B", "Very Good"
    elif score >= 60:
        return "C", "Good"
    elif score >= 40:
        return "D", "Average"
    else:
        return "F", "Needs Improvement"

# -----------------------------
# Dashboard
# -----------------------------
if menu == "Dashboard":
    st.title("🎓 Smart Campus Information System")
    st.subheader("Dayananda Sagar College of Engineering")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Registered Students", len(st.session_state.students))

    with col2:
        st.metric("Course Enrollments", len(st.session_state.enrollments))

    with col3:
        st.metric("Modules", 8)

    st.image(
        "https://images.unsplash.com/photo-1523050854058-8df90110c9f1",
        use_container_width=True
    )

# -----------------------------
# Student Registration
# -----------------------------
elif menu == "Student Registration":

    st.title("📝 Student Registration & Grade Evaluation")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        score = st.number_input("Exam Score", 0.0, 100.0)

        submit = st.form_submit_button("Register Student")

        if submit:
            grade, remark = evaluate_grade(score)
            student_id = 100 + len(st.session_state.students) + 1

            student = {
                "ID": student_id,
                "Name": name,
                "Score": score,
                "Grade": grade,
                "Remark": remark
            }

            st.session_state.students.append(student)

            st.success("Student Registered Successfully")

    if st.session_state.students:
        st.subheader("Registered Students")
        st.dataframe(pd.DataFrame(st.session_state.students))

# -----------------------------
# Course Enrollment
# -----------------------------
elif menu == "Course Enrollment":

    st.title("📚 Course Enrollment")

    if not st.session_state.students:
        st.warning("Please register students first")

    else:
        student_names = [s["Name"] for s in st.session_state.students]

        selected_student = st.selectbox(
            "Select Student",
            student_names
        )

        course = st.text_input("Course Name")
        credits = st.number_input("Credits", 1, 10)

        if st.button("Add Course"):

            if selected_student not in st.session_state.enrollments:
                st.session_state.enrollments[selected_student] = []

            st.session_state.enrollments[selected_student].append({
                "Course": course,
                "Credits": credits
            })

            st.success("Course Added Successfully")

        if selected_student in st.session_state.enrollments:
            st.subheader("Enrolled Courses")
            st.dataframe(
                pd.DataFrame(st.session_state.enrollments[selected_student])
            )

# -----------------------------
# Student Records
# -----------------------------
elif menu == "Student Records":

    st.title("📋 Student Record Management")

    records = []

    if st.session_state.students:
        for s in st.session_state.students:
            records.append({
                "ID": s["ID"],
                "Name": s["Name"],
                "Grade": s["Grade"]
            })

        st.dataframe(pd.DataFrame(records))

    st.subheader("Event Participation Analysis")

    event_a = {"Priya", "Rahul", "Anita", "Kiran"}
    event_b = {"Rahul", "Anita", "Sneha"}

    st.write("Event A:", event_a)
    st.write("Event B:", event_b)
    st.write("Common Participants:", event_a & event_b)
    st.write("All Participants:", event_a | event_b)

# -----------------------------
# Sorting & Searching
# -----------------------------
elif menu == "Sorting & Searching":

    st.title("🔍 Sorting & Searching Student IDs")

    if not st.session_state.students:
        st.warning("No students registered")

    else:
        ids = [s["ID"] for s in st.session_state.students]

        st.write("Original IDs:", ids)

        sorted_ids = sorted(ids)

        st.write("Sorted IDs:", sorted_ids)

        search_id = st.number_input("Search Student ID", 100, 1000)

        if st.button("Search"):
            if search_id in sorted_ids:
                st.success(f"ID {search_id} Found")
            else:
                st.error("ID Not Found")

# -----------------------------
# Fee Calculator
# -----------------------------
elif menu == "Fee Calculator":

    st.title("💰 Student Fee Calculator")

    tuition = st.number_input("Tuition Fee", 0)
    hostel = st.number_input("Hostel Fee", 0)
    transport = st.number_input("Transport Fee", 0)

    total = tuition + hostel + transport

    st.subheader("Fee Breakdown")

    st.write(f"Tuition Fee: ₹{tuition}")
    st.write(f"Hostel Fee: ₹{hostel}")
    st.write(f"Transport Fee: ₹{transport}")

    st.success(f"Total Fee = ₹{total}")

# -----------------------------
# File Handling
# -----------------------------
elif menu == "File Handling":

    st.title("📂 File Handling")

    if st.button("Generate Student File"):

        df = pd.DataFrame(st.session_state.students)
        df.to_csv("student_records.csv", index=False)

        st.success("CSV File Generated")

        st.dataframe(df)

# -----------------------------
# Directory Scanner
# -----------------------------
elif menu == "Directory Scanner":

    st.title("📁 Directory Scanner")

    path = st.text_input("Enter Directory Path", ".")

    if st.button("Scan Directory"):

        if os.path.exists(path):
            files = os.listdir(path)
            st.success("Directory Scanned Successfully")
            st.write(files)
        else:
            st.error("Invalid Directory Path")

# -----------------------------
# Performance Analytics
# -----------------------------
elif menu == "Performance Analytics":

    st.title("📊 Performance Analytics")

    data = {
        "Name": ["Priya", "Rahul", "Anita", "Kiran", "Sneha"],
        "Math": [88, 75, 95, 60, 82],
        "Science": [92, 80, 89, 72, 78],
        "English": [85, 70, 93, 68, 88]
    }

    df = pd.DataFrame(data)

    st.dataframe(df)

    st.subheader("Statistics")
    st.write(df.describe())

    subjects = ["Math", "Science", "English"]
    averages = [df[s].mean() for s in subjects]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(subjects, averages)
    ax.set_title("Average Subject Scores")
    ax.set_ylim(0, 100)

    st.pyplot(fig)