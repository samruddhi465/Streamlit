import streamlit as st
import google.generativeai as genai

st.title("welcome to my streamlit app")

User_input =st.text_input("ASK ME ANYTHING")

genai.configure(api_key="AIzaSyCIvjlEBhWMa6llJwh7jTwKBiMJAhLlS88")

model = genai.GenerativeModel("models/gemini-2.5-flash")

if User_input:
  response =model.generate_content(User_input)
  st.write("Response -", response.text)
