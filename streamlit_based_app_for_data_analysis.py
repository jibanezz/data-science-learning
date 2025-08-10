import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

st.title('My Streamlit App')

file = st.file_uploader('Choose a file', type=['csv'])

if file is not None:
    df = pd.read_csv(file)  # read directly
    st.dataframe(df.head(10))

    option = st.selectbox('Which plot you want to do', ['scatter', 'line plot', 'bar plot'])

    if option == 'scatter':
        col1 = st.selectbox('Please choose a first column', df.columns)
        col2 = st.selectbox('Please choose a second column', df.columns)

        if col1 and col2:
            fig, ax = plt.subplots()
            ax.scatter(df[col1], df[col2])
            ax.set_xlabel(col1)
            ax.set_ylabel(col2)
            st.pyplot(fig)
else:
    st.info("Please upload a CSV file.")
