from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

st.header("Chat with OpenAI")

user_input = st.text_input("Enter your message:")

if st.button("Send") and user_input:
    res = model.invoke(user_input)
    st.write(res.content)
