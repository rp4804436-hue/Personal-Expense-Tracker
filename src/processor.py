import pandas as pd

class ExpenseProcessor:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df['Month'] = self.df['Date'].dt.strftime('%B')
        self.df['Day'] = self.df['Date'].dt.day_name()

    def get_kpis(self):
        stats = {
            "total_spend": self.df['Amount'].sum(),
            "avg_spend": self.df['Amount'].mean(),
            "max_spend": self.df['Amount'].max(),
            "top_category": self.df.groupby('Category')['Amount'].sum().idxmax()
        }
        return stats

    def get_monthly_summary(self):
        return self.df.groupby('Month')['Amount'].sum().reset_index()