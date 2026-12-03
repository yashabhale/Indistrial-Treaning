import streamlit as st
import pandas as pd

st.title("My Streamlit App")
st.write(":streamlit: this is a simple Streamlit app with some controls.")
st.text("Let get started with some controls!")

name = st.text_input("Enter your name:")
if st.button("Greet"):
    st.success(f"Hello, {name}!")

upload_file = st.file_uploader("Upload a CSV file", type=["csv"])
if upload_file:
    df =pd.read_csv(upload_file)
    st.dataframe(df)

st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold,*Italic*,'code',[Link](https://streamlit.io)")

st.text_input("Enter some text:")
st.text_area("Enter a longer text:")
st.number_input("Pick a number",min_value=0, max_value=100)
st.slider("Pick a range", min_value=0, max_value=100, value=(25, 75))
st.selectbox("Pick an option", options=["Option 1", "Option 2", "Option 3"])    
st.multiselect("Pick multiple options", options=["Option A", "Option B", "Option C"])   
st.radio("Pick one option", options=["Choice 1", "Choice 2", "Choice 3"])   
st.checkbox("Check me!")

option =st.radio("Choose view",["Show Chart","ShowTable"])
if option == "Show Chart":
    st.write ("Chart would appeat")
else:
    st.write("Table would appear here")

with st.form("login_form"):
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Submit")
    
    if submitted:
        st.success(f"Logged in as {username}")
