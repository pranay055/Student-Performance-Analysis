import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Quick sample data dictionary for a student dataset
data = {
    "StudentID": [1, 2, 3, 4, 5],
    "Name": ["Alex", "Jordan", "Taylor", "Morgan", "Jamie"],
    "Math": [85, 58, 45, 92, 67],
    "Science": [90, 62, 50, 88, 72],
    "Status": ["Pass", "Pass", "Fail", "Pass", "Pass"]
}
df = pd.DataFrame(data)

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Charts", "Insights"])

# ---- 1. DASHBOARD PAGE ----
if page == "Dashboard":
    st.title("🎓 Student Performance Dashboard")
    st.write("Welcome! Here is a quick overview of the student data.")
    
    total_students = len(df)
    avg_math = df["Math"].mean()
    
    col1, col2 = st.columns(2)
    col1.metric("Total Students", total_students)
    col2.metric("Average Math Score", f"{avg_math:.1f}%")
    st.dataframe(df)

# ---- 2. CHARTS PAGE ----
elif page == "Charts":
    st.title("📊 Performance Charts")
    fig, ax = plt.subplots()
    ax.bar(df["Name"], df["Math"], color='skyblue', label='Math')
    ax.bar(df["Name"], df["Science"], color='salmon', alpha=0.7, label='Science')
    ax.set_ylabel("Scores")
    ax.legend()
    st.pyplot(fig)

# ---- 3. INSIGHTS PAGE ----
elif page == "Insights":
    st.title("💡 Data Insights")
    failing_students = df[df["Status"] == "Fail"]
    if not failing_students.empty:
        st.warning(f"{len(failing_students)} student(s) need extra support.")
        st.dataframe(failing_students)