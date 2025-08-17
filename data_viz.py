import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def main():
    df = pd.read_csv('data/sales.csv', parse_dates=['date'])
    df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
    rev = df.groupby('month')['revenue'].sum().reset_index()

    # Plot
    plt.figure()
    plt.plot(rev['month'], rev['revenue'], marker='o')
    plt.title('Revenue by Month')
    plt.xlabel('Month')
    plt.ylabel('Revenue')
    Path('output').mkdir(exist_ok=True)
    out = Path('output/revenue_by_month.png')
    plt.savefig(out, bbox_inches='tight')
    print(f'Saved chart to {out}')

if __name__ == '__main__':
    main()
