import streamlit as st
import pandas as pd
import numpy as np

df = pd.DataFrame({"first_col": [1, 2, 3, 4, 5], "second_col": [1, 4, 9, 16, 25]})

st.write("Here is the data:")
st.write(df)

chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])
st.line_chart(chart_data)

