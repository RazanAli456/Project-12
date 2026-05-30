import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns
df = pd.read_csv("Gapminder(2007).csv")
print(df.head())
print(df.columns)
grouped_df = df.groupby('continent').mean(numeric_only=True)
grouped_df = grouped_df.reset_index()
print(grouped_df)
plots = sns.barplot(x=grouped_df['continent'], y=grouped_df['life_exp'],color='Teal')
#plt.annotate(
#   text,           # Text to display
#   xy=(x, y),      # Point to annotate
#    xytext=(x1, y1),# Position of the text
#    arrowprops=dict(arrowstyle='->'))
for bar in plots.patches:
    x=bar.get_x() + bar.get_width() / 2
    y=bar.get_height()
    text=format(bar.get_height(), '.2f')
    plots.annotate(text,(x,y),size=12,ha='center',va='center')
    plt.xlabel('continent')
    plt.ylabel('life_exp')
    plt.title('Annotate')
plt.show()