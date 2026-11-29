import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st
tips = sns.load_dataset('tips')
nut = pd.read_csv("./6-viz/data/fast_food_nutrition_cleaned.csv")
tips['tip_pct'] = tips['tip'] / tips['total_bill']
column = "tip_pct"

value = "protein_g"
nut_pivot = nut.pivot_table(index='company', columns='calories', values=value, aggfunc='mean')
fig3, ax3 = plt.subplots()
sns.heatmap(data=nut_pivot, annot=True, cmap='coolwarm', ax=ax3)
st.pyplot(fig3)

# select a tip row at random
tip_row = tips.sample(n=1)

fig2 = sns.lmplot(data=tips, x='total_bill', y='tip', hue='smoker')
# add the tip_row to the plot as a red dot
plt.scatter(tip_row['total_bill'], tip_row['tip'], color='lime', s=50, label='Random Tip Row')
st.pyplot(fig2)

fig1, ax1 = plt.subplots()
sns.histplot(data=tips, x=column, bins=20, kde=True, ax=ax1, 
             line_kws={'linestyle': '--', 'linewidth': 1}    )
ax1.set_title(f"Histogram of {column}")
# calculate mean and median
mean = tips[column].mean()
median = tips[column].median()

# add vertical lines for mean and median
ax1.axvline(mean, color='red', linestyle='--', linewidth=1, label=f'Mean: {mean:.2f}')
ax1.axvline(median, color='blue', linestyle='--', linewidth=1, label=f'Median: {median:.2f}')
ax1.legend()

st.pyplot(fig1)


st.dataframe(tips)
st.dataframe(nut)