import streamlit as st
import pandas as pd
import numpy as np
st.title("Streamlit Demo")
st.write("This is a simple Streamlit app to demonstrate its capabilities.") 

df = pd.DataFrame({'first column': [1, 2, 3, 4], 'second column': [10, 20, 30, 40]})
st.write("Here's a simple DataFrame:")
st.dataframe(df)    

charts_data = pd.DataFrame(np.random.randn(20, 3), columns=['a', 'b', 'c']  )
st.write("Here's a simple chart:")
st.line_chart(charts_data)  