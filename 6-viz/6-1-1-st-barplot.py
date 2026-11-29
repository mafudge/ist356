import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
pengo = sns.load_dataset("penguins")
pengo['count'] = 1

st.dataframe(pengo)
figure, series1 = plt.subplots()
c1,c2 = st.columns(2)
filter_column = c1.selectbox("Select Column to Filter", options=pengo.columns.insert(0, "No Filter"))
if filter_column and filter_column != "No Filter":
    # generates the values
    column_values = pengo[filter_column].unique()
else:
    column_values = []
filter_value = c2.selectbox("Select Value to Filter", options=column_values)

a,b,c = st.columns(3)
with a:
    x_value = st.selectbox("Select X-axis", options=pengo.columns)
with b:
    y_value = st.selectbox("Select Y-axis", options=pengo.columns)
with c:
    hue_value = st.selectbox("Select Hue", options=pengo.columns)
title = f"Scatterplot of {y_value} vs {x_value} by {hue_value}"
#performs the filder
pengo_filtered = pengo[pengo[filter_column] == filter_value] if filter_column and filter_column != "No Filter" else pengo
sns.scatterplot(data=pengo_filtered, 
            x=x_value, 
            y=y_value, 
            hue=hue_value, 
            #estimator="mean", 
            #errorbar="ci",
            ax=series1).set_title(title)
st.pyplot(figure)
