import streamlit as st
import time
# st.title("MRECW Girls")
# st.write("This is a sample Streamlit for the MRECW Girls")
# st.header("About MRECW")
# st.text("MRECW stands for Malla Reddy Engineering College For Women")
# st.subheader("Our Mission")
# Input methods
name=st.text_input("Enter your name:")
st.write("Name:", name)

st.write("Hello", name)
age=st.number_input("Enter your age:", min_value=0, max_value=100)
st.write("Age:", age)
branch= st.selectbox("Select your branch:", ["CSE", "CS", "ECE", "EEE", "MECH"])
st.write("Branch:", branch)
skills= st.multiselect("Select your skills:", ["Python", "Java", "C++", "Data Science", "Machine Learning"])
st.write("Skills:", skills)
gender= st.radio("Select your gender:", ["Male", "Female", "Other"])
st.write("Gender:", gender)
marks = st.slider("Select your marks:", 0, 100)
st.write("Marks:", marks)
resume = st.file_uploader("Upload your resume:", type=["pdf", "docx"])
spin = st.spinner("Processing...")
with spin:
    time.sleep(5)
    st.success("Done!")
    