import streamlit as st
st.title("make a simple calculator app") 

num1= st.number_input("enter first number")
num2= st.number_input("enter second number")
operation =st.selection("choose operation",["add","substract","multiply","divide"])

if st.button("calculate"):
    if operation=="add":
        result=num1+num2
    elif operation=="substract":
        result=num1-num2
    elif operation=="multiply":
        result=num1*num2
    elif operation=="divide":
        result=num1/num2
        

