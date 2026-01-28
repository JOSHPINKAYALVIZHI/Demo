import streamlit as st

st.title("Basic Logic Web Page")
st.write("Simple Streamlit Web App for Beginners")

name = st.text_input("Enter your name")
number = st.number_input("Enter a number", step=1)

if st.button("Check"):
    st.info(f"Welcome {name} 🎉")

    if number % 2 == 0:
        st.write("The number is EVEN")
    else:
        st.write("The number is ODD")
