import streamlit as st
import pandas as pd

st.title("Student Decision Dashboard")

st.divider()

st.subheader("📁 Upload Student Data")

uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:
    
    df = pd.read_csv(uploaded_file)

    st.sidebar.title("🎛️ Filter Controls")

    filter_option = st.sidebar.selectbox(
        "Select Filter:",
        ["All Students", "Only Pass", "Only Fail", "Only Need Help"]
    )

    attendance_filter = st.sidebar.selectbox(
    "Select Attendance Filter:",
    ["All Attendance Levels", "High Attendance (>= 80)", "Medium Attendance (60-79)", "Low Attendance (< 60)"]
    )

    search_name = st.sidebar.text_input("Enter student name:")

    if filter_option == "All Students":
        filtered_df = df
    elif filter_option == "Only Pass":
        filtered_df = df[df['Decision'] == 'Pass']
    elif filter_option == "Only Fail":
        filtered_df = df[df['Decision'] == 'Fail']
    elif filter_option == "Only Need Help":
        filtered_df = df[df['Needs_Help'] == 'Yes']

    if attendance_filter == "High Attendance (>= 80)":
        filtered_df = filtered_df[filtered_df["Attendance"] >= 80]

    elif attendance_filter == "Medium Attendance (60-79)":
        filtered_df = filtered_df[(filtered_df["Attendance"] >= 60) & (filtered_df["Attendance"] <= 79)]

    elif attendance_filter == "Low Attendance (< 60)":
        filtered_df = filtered_df[filtered_df["Attendance"] < 60]


    if search_name:
        st.subheader(f"🔍 Search Results for: {search_name}")

        search_results = df[df['Student_Name'].str.contains(search_name, case=False, na=False)]

        if len(search_results) > 0:
            st.dataframe(search_results)
            st.write(f"**Found {len(search_results)} student(s)**")
            
        else:
            st.write("❌ No students found with that name.")

    st.subheader(f"📋 {filter_option}")
    st.dataframe(filtered_df)

    st.subheader("🏆 Top 5 Students (By Marks)")

    top_students = filtered_df.sort_values(by="Marks", ascending=False).head(5)
    
    st.dataframe(top_students)

    st.divider()

    if filter_option == "All Students":
        st.subheader("📊 Decision Summary")

        st.write("**Pass/Fail Results:**")
        decision_counts = df['Decision'].value_counts()
        st.write(decision_counts)

        st.bar_chart(df['Decision'].value_counts())

        st.write("")

        st.write("**Students Needing Help:**")
        help_counts = df['Needs_Help'].value_counts()
        st.write(help_counts)

        st.divider()

        st.subheader("⚠️ Students Who Need Help")
        
        students_need_help = df[df['Needs_Help'] == 'Yes']
    
        st.dataframe(students_need_help)

        st.bar_chart(df['Needs_Help'].value_counts())