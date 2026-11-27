import streamlit as st
import pandas as pd
import requests
from io import StringIO
st.title ("Data analysis Gampinder")
st.write ("Choose continent and I'll show you the graph of life expactancy")
url = "https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv"
response = requests.get(url)
df = pd.read_csv(StringIO(response.text))
selected_year = st.slider("Year:", 1952, 2007, 2007, step=5)
continents = df["continent"].unique()
selected_continent = st.selectbox("Choose continent:", continents)
filtered_df = df[(df["continent"] == selected_continent) & (df["year"] == selected_year)]
st.write(f"Data for the continent: {selected_continent} (selected continent)")
st.dataframe(filtered_df)
st.bar_chart(data=filtered_df, x="country", y="lifeExp")
st.write("### The link between wealth and life expactancy")
st.write("Every point - is country. On horizontal axis - GDP, on vertical - how long do people live.")
st.scatter_chart(data=filtered_df, x="gdpPercap", y="lifeExp", color="country")
