import streamlit as st
import pandas as pd

@st.cache_data                     # loads the file once, not on every rerun
def load():
    return pd.read_csv("cars_poor.csv")

df = load()

st.title("Sethu's first streamlit")
st.header("Full figure")

st.markdown("This app uses data to find correlations between poverty percentage and car ownership in UK LSOAs")
# st.write(anything)
# st.write(anything) #text, numbers, dataframes, works for all 
# st.metric ("Total", 1234) #For big headline figures
st.subheader("Full datasewt")
st.dataframe(df) #creates an interactive table
st.table(df.head())

# Built in charts: 
st.subheader("Scatter chart")
# st.bar_chart(df, x="area", y="value")
# st.line_chart(df, x="year", y="value")
# st.scatter_chart(df, x="perc_nocars", y="perc_poor")
st.scatter_chart(df, x = "perc_nocars", y = "perc_poor")

#Widgets

# la = st.selectbox()

# la = st.selectbox("Local authority", sorted(df["la"].unique()))

# filtered = df[df["la"] == la]

# st.dataframe(filtered)
# st.scatter_chart(filtered, x="perc_nocars", y="perc_poor")

#RANGE SLIDER 
st.subheader("Range slider")
low, high = st.slider("% poor", 0, 100, (0,100))


filtered = df[(df["perc_poor"] >= low) &(df["perc_poor"] <= high)]


# LAYOUT 
st.subheader("Sidebar")

la = st.sidebar.selectbox(label = "LSOA name", options = ["LSOA", "LSOA name", "LA","perc_poor","perc_nocars"])

col1, col2 = st.columns(2)
col1.metric("Areas",len(filtered))
col2.metric("Mean % poor", round(filtered["perc_poor"].mean(),1))

st.subheader("Raw data")
show = st.checkbox("Show raw data")
if show: 
    st.dataframe(df)

# st.pyplot(fig)