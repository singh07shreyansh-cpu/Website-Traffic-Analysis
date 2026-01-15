import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="Website Traffic Analysis", layout="wide")

st.title("📊 Website Traffic Analysis Dashboard")

#Load dataset
df = pd.read_csv(r"C:\Users\TECH-GENIUSES\Desktop\Pratik Imfotech Internship\Website Traffic Analysis\data\traffic.csv")

# Calculate Bounce Rate
# Assuming your dataset has a column "bounced" where 1 = bounced, 0 = not bounced
bounce_rate = (df["bounced"].sum() / df["session_id"].nunique()) * 100



# KPIs
col1,col2,col3 = st.columns(3)
col1.metric("Total Sessions", df["session_id"].nunique())
col2.metric("Bounce Rate (%)", bounce_rate)
col3.metric("Avg Session Duration (sec)", int(df["session_duration"].mean()))

# Popular Pages
popular_pages = df["page"].value_counts().reset_index() 
popular_pages.columns = ["page", "count"] 
fig1 = px.bar(popular_pages, x="page", y="count", title="Popular Pages") 
st.plotly_chart(fig1, use_container_width=True)

# Entry vs Exit
fig2 = px.histogram(df, x="entry_page", title="Entry vs Exit")
st.plotly_chart(fig2, use_container_width=True)

# Traffic Source
fig3 = px.pie(df, names="traffic_source", title="Traffic Source")
st.plotly_chart(fig3, use_container_width=True)

# Device
fig4 = px.pie(df, names="device", title="Device")
st.plotly_chart(fig4, use_container_width=True)

# Data Preview
with st.expander("📂 View Raw Data"):
    st.dataframe(df.head(100))
