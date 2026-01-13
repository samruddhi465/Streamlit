import streamlit as st 

st.title("some basic commands like slider button etc")

age = st.slider("Enter your age",0,100,25)
city=st.selectbox("choose your city",["delhi","mumbai","pune"])
                  
if st.button("show details"):
    st.write("age",age)
    st.write("city",city)
                  