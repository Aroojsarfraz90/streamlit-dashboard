import streamlit as st
import pandas as pd

# Page config
st.set_page_config(page_title="Pro Dashboard", layout="wide")

# Title
st.title("📊 Student Analytics Pro Dashboard")

st.write("Welcome! This is a professional dashboard built with Streamlit 🚀")

# Sidebar
st.sidebar.header("⚙️ Controls")

name = st.sidebar.text_input("Enter Name")
marks = st.sidebar.slider("Select Marks", 0, 100, 50)

subject = st.sidebar.selectbox("Select Subject", ["Math", "Physics", "CS"])

# Main display
col1, col2, col3 = st.columns(3)

col1.metric("Selected Marks", marks)
col2.metric("Subject", subject)
col3.metric("Status", "Pass ✅" if marks > 50 else "Fail ❌")

st.divider()

# Result section
st.subheader("📌 Student Result")

if name:
    st.success(f"Student: {name}")
    st.info(f"Subject: {subject}")
    st.write(f"Marks: {marks}")

    if marks > 50:
        st.success("🎉 Congratulations! You Passed")
    else:
        st.error("❌ You Failed")

# Data section
st.subheader("📊 Class Overview Data")

data = {
    "Students": ["Arooj", "Ali", "Sara", "Ahmed", "Zain"],
    "Marks": [90, 70, 85, 60, 95]
}

df = pd.DataFrame(data)

st.dataframe(df)

# Charts
st.bar_chart(df.set_index("Students"))

st.divider()

st.subheader("📈 Analytics Summary")

st.line_chart(df["Marks"])