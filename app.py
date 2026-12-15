import streamlit as st
import pandas as pd

@st.cache_data                     # loads the file once, not on every rerun
def load():
    return pd.read_csv("cars_poor.csv")

df = load()

st.title("My app")
st.header("Section")
st.subheader("Smaller section")
st.markdown("Some **markdown** text")
# st.write(anything)
# st.write(anything) #text, numbers, dataframes, works for all 
st.metric ("Total", 1234) #For big headline figures

st.dataframe(df) #creates an interactive table
st.table(df.head())

# Built in charts: 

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

low, high = st.slider("% poor", 0, 100, (0,100))


filtered = df[(df["perc_poor"] >= low) &(df["perc_poor"] <= high)]


# LAYOUT 


la = st.sidebar.selectbox(label = "LSOA name", options = ["LSOA", "LSOA name", "LA","perc_poor","perc_nocars"])

col1, col2 = st.columns(2)
col1.metric("Areas",len(filtered))
col2.metric("Mean % poor", round(filtered["perc_poor"].mean(),1))

show = st.checkbox("Show raw data")
if show: 
    st.dataframe(df)

# st.pyplot(fig)