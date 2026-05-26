import streamlit as st

st.title("My First App")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write("Hello ", name)
