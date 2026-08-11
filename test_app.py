import streamlit as st

st.title("💰 Voice Expense Tracker")

st.write("Streamlit is working!")

name = st.text_input("Enter your name")

if st.button("Test"):
    st.success(f"Hello {name}!")