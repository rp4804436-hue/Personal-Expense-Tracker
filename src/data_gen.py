import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(records=200):
    categories = ['Food', 'Rent', 'Transport', 'Shopping', 'Bills', 'Entertainment', 'Health']
    methods = ['Cash', 'Credit Card', 'UPI', 'Net Banking']
    
    data = []
    start_date = datetime(2026, 1, 1)
    
    for i in range(records):
        date = start_date + timedelta(days=np.random.randint(0, 120))
        data.append({
            'Date': date.strftime('%Y-%m-%d'),
            'Category': np.random.choice(categories),
            'Amount': round(np.random.uniform(10, 1500), 2),
            'Payment_Method': np.random.choice(methods),
            'Description': f"Transaction {i+1}"
        })
    
    df = pd.DataFrame(data)
    df.to_csv('data/expenses.csv', index=False)
    return df