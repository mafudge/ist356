import streamlit as st
import plotly.express as px
import pandas as pd
import seaborn as sns
pengo = sns.load_dataset("penguins")
pengo['count'] = 1

# Unlike seaborn, PX does not automatically count the number of rows for each species, so we add a count column to the dataframe.


st.title('Plotly Express Example - wrong')
fig1 = px.bar(pengo, x="species", y="count", color="species", barmode="group")
st.plotly_chart(fig1)

pengo_grouped = pengo.pivot_table(
    index='species', values='count', aggfunc='sum').reset_index()


st.title('Plotly Express Example - correct')
fig2 = px.bar(pengo_grouped, x="species", y="count", color="species", barmode="group")
st.plotly_chart(fig2)


st.dataframe(pengo_grouped)

pengo2 = pengo.pivot_table(index=['island', "sex"], values='body_mass_g', aggfunc='mean').reset_index()
fig3 = px.bar(pengo2, x="island", y="body_mass_g", color="sex", barmode="group")
st.plotly_chart(fig3)


fig4 = px.scatter(pengo, x="bill_length_mm",  y="bill_depth_mm", color="species")
st.plotly_chart(fig4)
