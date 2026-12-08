import streamlit as st

st.title('Streamlit text Input')

name = st.text_input('What is your name?')

if name:
    st.write(f'Hello {name}!')

age = st.slider("select age", 1, 100, 10)

options= ['apple', 'banana', 'orange']
choice = st.selectbox('What is your favorite fruit?', options)
st.write(choice)

