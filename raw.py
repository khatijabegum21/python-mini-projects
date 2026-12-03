import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
st.set_page_config(page_title="Sales Dashboard",layout="wide")
st.title("Sales Dashboard")
Data={
    "Region":["North","South","East","West","North","South","East","West"],
    "Sales":[200,150,None,300,250,None,220,280],
    "Profit":[50,30,30,None,60,35,None,70],
    "Category":["Electronics","Clothing","Furniture","Electronics","Clothing","Furniture"]
}
df=pd.DataFrame(Data)
st.subheader("Sales Data")
st.write(df)
df.fillna(df.mean(numeric_only=True), inplace=True)
st.sidebar.subheader("Filter data")
region=st.sidebar.selectbox("SElect Region",df["Region"].unique())
filter=df[df["Region"]==region]
#KPI'()
total_sales=filter['Sales'].sum()
total_profit=filter['Profit'].sum()
col1,col2=st.columns(2)
col1.metric("Total Sales",f"{total_sales:,.2f}")
col2.metric("Total Profit",f"{total_profit:,.2f}")
st.subheader("Sales by Category")
cat_data=filter.groupby("Category")["Sales"].sum()
fig,ax=plt.subplots(figsize=(8,5))
ax.bar(cat_data.index,cat_data.value)
ax.set_xlabel("Category")
ax.set_ylable("Sales")
st.pyplot(fig)
st.subheader("Profit Ditribution")
fig2,ax2=plt.subplot(Figsize=(8,5))
ax2.pie(filter["Profit"],lables=filter["Category"],)