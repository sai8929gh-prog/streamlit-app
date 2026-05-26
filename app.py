import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Title
st.title("📊 Tips Dataset Dashboard")

# Load predefined dataset
df = sns.load_dataset("tips")

# Show dataset
st.subheader("Dataset Preview")
st.dataframe(df)

# Sidebar filters
st.sidebar.header("Filters")

day = st.sidebar.selectbox("Select Day", df["day"].unique())
sex = st.sidebar.selectbox("Select Gender", df["sex"].unique())

filtered_df = df[(df["day"] == day) & (df["sex"] == sex)]

st.subheader("Filtered Data")
st.write(filtered_df)

# Metrics
st.subheader("Key Metrics")

total_bill = filtered_df["total_bill"].sum()
avg_tip = filtered_df["tip"].mean()

st.metric("Total Bill", round(total_bill, 2))
st.metric("Average Tip", round(avg_tip, 2))

# Plot 1: Total bill by day
st.subheader("Total Bill by Day")

fig1, ax1 = plt.subplots()
sns.barplot(x="day", y="total_bill", data=df, ax=ax1)
st.pyplot(fig1)

# Plot 2: Tip by gender
st.subheader("Tips by Gender")

fig2, ax2 = plt.subplots()
sns.boxplot(x="sex", y="tip", data=df, ax=ax2)
st.pyplot(fig2)

# Plot 3: Scatter plot
st.subheader("Bill vs Tip")

fig3, ax3 = plt.subplots()
sns.scatterplot(x="total_bill", y="tip", hue="sex", data=df, ax=ax3)
st.pyplot(fig3)