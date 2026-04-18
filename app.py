import streamlit as st
import pandas as pd

st.title("My First Dashboard 🚀")

name = st.text_input("Enter your name")
marks = st.slider("Enter your marks", 0, 100)

if name:
    st.write(f"Name: {name}")
    st.write(f"Marks: {marks}")

    if marks > 50:
        st.success("Pass ✅")
    else:
        st.error("Fail ❌")

st.subheader("Class Data 📊")

data = {
    "Students": ["Arooj", "Ali", "Sara"],
    "Marks": [90, 70, 85]
}

df = pd.DataFrame(data)

st.dataframe(df)
st.bar_chart(df.set_index("Students"))