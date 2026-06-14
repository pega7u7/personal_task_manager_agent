import streamlit as st
from agent import process_ai_command

st.title("🤖 Personal Task Manager Agent")

user_input = st.text_input(
    "Type your message"
)

if st.button("Send"):

    response = process_ai_command(
        user_input
    )

    st.write("Response:")
    st.write(response)