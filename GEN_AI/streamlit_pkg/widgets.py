import streamlit as st 
import pandas as pd



st.title("Streamlit Demo")

name = st.text_input("Enter your name:")

age = st.slider("Select your age:", 0, 100, 25)
st.write(f"Your age is: {age}")
if name:
    st.write(f"Hello, {name}! Welcome to Streamlit.")
# ================================
st.write("\n\nHere's multi-select options:")
options1 = st.multiselect("Select your favorite colors:", ["Red", "Green", "Blue", "Yellow"])
choice1 = st.selectbox("Choose your favorite color:", options1)

st.write(f"Your favorite colors are: {', '.join(options1)}")
st.write(f"Your favorite color is: {choice1}")

# ===============================

st.write("\n\nHere's a selectbox with predefined options (single selection  ):")


options2= ["Python", "JavaScript", "Java", "C++"]
choice2 = st.selectbox("Choose your favorite programming language:", options2)
st.write(f"Your favorite programming language is: {choice2}")   

# ==============================
st.write("\n\n Here's a simple DataFrame:")
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}
df = pd.DataFrame(data)
st.write(df)
# ===============================
st.write("\n\n File Upload:")
upload_file = st.file_uploader("Upload a CSV file", type=["csv"])   

if upload_file is not None:
    df_uploaded = pd.read_csv(upload_file)
    st.write("Uploaded DataFrame:")
    st.dataframe(df_uploaded)