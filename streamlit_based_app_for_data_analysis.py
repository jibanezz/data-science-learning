import streamlit as st  

st.title('My streamit app')
file = st.file_uploader('Choose a file',type=None)
print(file)
