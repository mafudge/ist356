import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st  
tips = sns.load_dataset('tips')
pengo = sns.load_dataset('penguins')
nut = pd.read_csv("./6-viz/data/fast_food_nutrition_cleaned.csv")
tips['tip_pct'] = tips['tip'] / tips['total_bill']


# fig3, ax3 = plt.subplots()
pivot = nut.pivot_table(index='company', columns='protein_g', values='calories', aggfunc='mean')
sns.heatmap(data=pivot, annot=True, cmap='coolwarm', ax=ax3)
st.pyplot(fig3)

fig2 = sns.lmplot(data=pengo, x='bill_length_mm', y='body_mass_g', hue='species')

st.pyplot(fig2)

# this is a subplot already hybrid plot. 
fig1 =sns.lmplot(data=tips, x='total_bill', y='tip', hue='smoker')
fig1.figure.suptitle("Total Bill vs Tip by Sex")
st.pyplot(fig1)

fig, ax = plt.subplots()
column  = "tip_pct"
sns.histplot(data=tips, x=column, bins=20, hue='sex', kde=True, ax=ax).set_title(f"Histogram of {column}")
#add another subplot to the figure vertical dash lines for the mean and median
mean = tips[column].mean()
median = tips[column].median()
ax.axvline(mean, color='r', linestyle='--', label=f'Mean: {mean:.2f}')
ax.axvline(median, color='g', linestyle='--', label=f'Median: {median:.2f}')
ax.legend()
st.pyplot(fig)

st.dataframe(tips)
st.dataframe(nut)