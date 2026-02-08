import streamlit as  st
import pandas as pd
import numpy as np

# Title
st.title("Hello Streamlit")
# Simple Text
st.write("this is the simple text")

# create a simple dataframe
df = pd.DataFrame({
    'first_column' : [1, 2, 3, 4],
    'second_column' : [10, 20, 30, 40]
})

# Display dataframe
st.write("Here is the Dataframe")
st.write(df)

# line chart

chart_data = pd.DataFrame(
    np.random.randn(20, 3), columns=['a', 'b', 'c']
)
st.line_chart(chart_data)


#Widget

name = st.text_input('Enter your name:')

if name :
    st.write(f'Hello {name}')

age =st.slider("Select your ages",0, 100, 20)
st.write(f"Your age is {age}")

# drop down box
options = ['Python', 'LLM', 'GenAI', 'Docker']
choice = st.selectbox("Choose you favorite language:", options)
st.write(f'You selected {choice}.')

data = {
    'name': ['Madhupriya', 'Ragavi', 'Haripriya', 'Nithya'],
    'age': [22, 21, 23, 24],
    'city': ['Germany', 'UK', 'Delhi', 'Silkuvarpati']
}

df = pd.DataFrame(data)
st.write(df)

uploaded_file = st.file_uploader("Choose a CSV file", type= 'csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)
