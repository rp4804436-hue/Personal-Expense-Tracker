import matplotlib.pyplot as plt
import seaborn as sns

def plot_category_pie(df):
    data = df.groupby('Category')['Amount'].sum()
    fig, ax = plt.subplots(figsize=(8, 6))
    data.plot(kind='pie', autopct='%1.1f%%', ax=ax, colors=sns.color_palette('pastel'))
    ax.set_ylabel('')
    ax.set_title('Spending Distribution by Category')
    return fig

def plot_monthly_trend(df):
    data = df.groupby('Month')['Amount'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=data, x='Month', y='Amount', marker='o', ax=ax, color='#2ecc71')
    ax.set_title('Monthly Spending Trend')
    return fig