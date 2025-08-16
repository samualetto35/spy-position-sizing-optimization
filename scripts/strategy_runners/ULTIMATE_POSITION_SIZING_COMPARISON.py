import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def create_ultimate_comparison():
    """Create the ultimate position sizing comparison"""
    
    # Collect all results
    strategies = [
        {
            'Name': 'Original (/250)',
            'Divisor': 250,
            'Position_Percent': 0.400,
            'Final_Capital': 81700000,
            'Annualized_Return': 35.6,
            'Sharpe_Ratio': 0.129,
            'Max_Drawdown': -92.40,
            'Rebalancing': '6 months'
        },
        {
            'Name': 'Conservative (/350)',
            'Divisor': 350,
            'Position_Percent': 0.279,
            'Final_Capital': 94100000,
            'Annualized_Return': 38.0,
            'Sharpe_Ratio': 0.169,
            'Max_Drawdown': -77.97,
            'Rebalancing': '2 months'
        },
        {
            'Name': 'Ultra Conservative (/550)',
            'Divisor': 550,
            'Position_Percent': 0.179,
            'Final_Capital': 13400000,
            'Annualized_Return': 25.9,
            'Sharpe_Ratio': 0.184,
            'Max_Drawdown': -60.32,
            'Rebalancing': '2 months'
        },
        {
            'Name': 'Extreme Conservative (/1000)',
            'Divisor': 1000,
            'Position_Percent': 0.099,
            'Final_Capital': 1931423,
            'Annualized_Return': 15.0,
            'Sharpe_Ratio': 3.089,
            'Max_Drawdown': -38.86,
            'Rebalancing': '2 months'
        },
        {
            'Name': 'Hyper Conservative (/2500)',
            'Divisor': 2500,
            'Position_Percent': 0.040,
            'Final_Capital': 357087,
            'Annualized_Return': 6.2,
            'Sharpe_Ratio': 3.225,
            'Max_Drawdown': -17.47,
            'Rebalancing': '2 months'
        },
        {
            'Name': 'Minimal Risk (/10000)',
            'Divisor': 10000,
            'Position_Percent': 0.010,
            'Final_Capital': 139135,
            'Annualized_Return': 1.6,
            'Sharpe_Ratio': 3.295,
            'Max_Drawdown': -4.63,
            'Rebalancing': '2 months'
        }
    ]
    
    df = pd.DataFrame(strategies)
    
    # Create comprehensive visualization
    fig = plt.figure(figsize=(24, 16))
    
    # 1. Final Capital comparison
    ax1 = plt.subplot(3, 3, 1)
    bars = plt.bar(range(len(df)), df['Final_Capital'] / 1000000, 
                   color=['red', 'green', 'blue', 'orange', 'purple', 'brown'])
    plt.title('Final Capital by Strategy', fontsize=14, fontweight='bold')
    plt.ylabel('Final Capital (Millions $)')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, df['Final_Capital'])):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f'${val/1000000:.1f}M', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 2. Annualized Return comparison
    ax2 = plt.subplot(3, 3, 2)
    bars = plt.bar(range(len(df)), df['Annualized_Return'], 
                   color=['red', 'green', 'blue', 'orange', 'purple', 'brown'])
    plt.title('Annualized Return by Strategy', fontsize=14, fontweight='bold')
    plt.ylabel('Annualized Return (%)')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, df['Annualized_Return'])):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{val:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 3. Sharpe Ratio comparison
    ax3 = plt.subplot(3, 3, 3)
    bars = plt.bar(range(len(df)), df['Sharpe_Ratio'], 
                   color=['red', 'green', 'blue', 'orange', 'purple', 'brown'])
    plt.title('Sharpe Ratio by Strategy', fontsize=14, fontweight='bold')
    plt.ylabel('Sharpe Ratio')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, df['Sharpe_Ratio'])):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                f'{val:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 4. Max Drawdown comparison (positive values for better visualization)
    ax4 = plt.subplot(3, 3, 4)
    bars = plt.bar(range(len(df)), -df['Max_Drawdown'], 
                   color=['darkred', 'red', 'orange', 'yellow', 'lightgreen', 'green'])
    plt.title('Maximum Drawdown by Strategy', fontsize=14, fontweight='bold')
    plt.ylabel('Max Drawdown (%)')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, df['Max_Drawdown'])):
        plt.text(bar.get_x() + bar.get_width()/2, -val + 2,
                f'{val:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 5. Position Size comparison
    ax5 = plt.subplot(3, 3, 5)
    bars = plt.bar(range(len(df)), df['Position_Percent'], 
                   color=['red', 'green', 'blue', 'orange', 'purple', 'brown'])
    plt.title('Position Size as % of Capital', fontsize=14, fontweight='bold')
    plt.ylabel('Position Size (%)')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, df['Position_Percent'])):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
                f'{val:.3f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 6. Risk-Return Scatter Plot
    ax6 = plt.subplot(3, 3, 6)
    colors = ['red', 'green', 'blue', 'orange', 'purple', 'brown']
    for i, (_, row) in enumerate(df.iterrows()):
        plt.scatter(-row['Max_Drawdown'], row['Annualized_Return'], 
                   s=200, color=colors[i], alpha=0.7, label=row['Name'])
        plt.annotate(f"÷{row['Divisor']}", 
                    (-row['Max_Drawdown'], row['Annualized_Return']),
                    xytext=(5, 5), textcoords='offset points', fontsize=9)
    
    plt.title('Risk vs Return Profile', fontsize=14, fontweight='bold')
    plt.xlabel('Max Drawdown (% - Lower is Better)')
    plt.ylabel('Annualized Return (%)')
    plt.grid(True, alpha=0.3)
    
    # 7. Efficiency Frontier
    ax7 = plt.subplot(3, 3, 7)
    plt.plot(-df['Max_Drawdown'], df['Annualized_Return'], 'bo-', linewidth=2, markersize=8)
    for i, (_, row) in enumerate(df.iterrows()):
        plt.annotate(f"÷{row['Divisor']}", 
                    (-row['Max_Drawdown'], row['Annualized_Return']),
                    xytext=(5, 5), textcoords='offset points', fontsize=9)
    
    plt.title('Efficiency Frontier', fontsize=14, fontweight='bold')
    plt.xlabel('Risk (Max Drawdown %)')
    plt.ylabel('Return (Annualized %)')
    plt.grid(True, alpha=0.3)
    
    # 8. Return per Unit of Risk
    ax8 = plt.subplot(3, 3, 8)
    risk_adjusted_return = df['Annualized_Return'] / (-df['Max_Drawdown'])
    bars = plt.bar(range(len(df)), risk_adjusted_return, 
                   color=['red', 'green', 'blue', 'orange', 'purple', 'brown'])
    plt.title('Return per Unit of Risk', fontsize=14, fontweight='bold')
    plt.ylabel('Return / Drawdown Ratio')
    plt.xticks(range(len(df)), [f"÷{d}" for d in df['Divisor']], rotation=45)
    plt.grid(True, alpha=0.3)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, risk_adjusted_return)):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.005,
                f'{val:.3f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # 9. Summary Table
    ax9 = plt.subplot(3, 3, 9)
    ax9.axis('tight')
    ax9.axis('off')
    
    # Create summary table
    table_data = []
    for _, row in df.iterrows():
        table_data.append([
            f"÷{row['Divisor']}",
            f"${row['Final_Capital']/1000000:.1f}M",
            f"{row['Annualized_Return']:.1f}%",
            f"{row['Sharpe_Ratio']:.2f}",
            f"{row['Max_Drawdown']:.1f}%"
        ])
    
    table = ax9.table(cellText=table_data,
                     colLabels=['Strategy', 'Final Capital', 'Ann. Return', 'Sharpe', 'Max DD'],
                     cellLoc='center',
                     loc='center')
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.5)
    ax9.set_title('Summary Table', fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.savefig('/Users/a.sametyildiz/Desktop/spy_option2/ULTIMATE_POSITION_SIZING_ANALYSIS.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    
    # Save comprehensive CSV
    df.to_csv('/Users/a.sametyildiz/Desktop/spy_option2/ULTIMATE_COMPARISON.csv', index=False)
    
    return df

def print_ultimate_analysis(df):
    """Print ultimate analysis results"""
    print("🏆 ULTIMATE POSITION SIZING ANALYSIS RESULTS")
    print("="*80)
    
    # Find winners in each category
    max_capital_idx = df['Final_Capital'].idxmax()
    max_return_idx = df['Annualized_Return'].idxmax()
    max_sharpe_idx = df['Sharpe_Ratio'].idxmax()
    min_drawdown_idx = df['Max_Drawdown'].idxmax()  # Least negative
    
    print(f"\n🥇 WINNERS BY CATEGORY:")
    print(f"   💰 Highest Final Capital: {df.iloc[max_capital_idx]['Name']} (${df.iloc[max_capital_idx]['Final_Capital']/1000000:.1f}M)")
    print(f"   📈 Highest Annualized Return: {df.iloc[max_return_idx]['Name']} ({df.iloc[max_return_idx]['Annualized_Return']:.1f}%)")
    print(f"   ⚖️  Best Sharpe Ratio: {df.iloc[max_sharpe_idx]['Name']} ({df.iloc[max_sharpe_idx]['Sharpe_Ratio']:.3f})")
    print(f"   🛡️  Lowest Drawdown: {df.iloc[min_drawdown_idx]['Name']} ({df.iloc[min_drawdown_idx]['Max_Drawdown']:.2f}%)")
    
    print(f"\n📊 POSITION SIZING INSIGHTS:")
    print(f"   • Position sizes range from 0.010% to 0.400% of capital")
    print(f"   • Sweet spot appears to be around ÷350 for maximum absolute returns")
    print(f"   • Ultra-conservative sizing (÷1000+) maximizes Sharpe ratios")
    print(f"   • Risk-return tradeoff clearly visible across the spectrum")
    
    print(f"\n🎯 STRATEGY RECOMMENDATIONS:")
    print(f"   💎 For Maximum Wealth: Use ÷350 strategy (${df.iloc[max_capital_idx]['Final_Capital']/1000000:.1f}M final)")
    print(f"   📊 For Best Risk-Adjusted: Use ÷{df.iloc[max_sharpe_idx]['Divisor']} strategy (Sharpe: {df.iloc[max_sharpe_idx]['Sharpe_Ratio']:.3f})")
    print(f"   🛡️  For Minimum Risk: Use ÷{df.iloc[min_drawdown_idx]['Divisor']} strategy ({df.iloc[min_drawdown_idx]['Max_Drawdown']:.1f}% max DD)")
    
    print(f"\n📈 RETURN SPECTRUM:")
    for _, row in df.iterrows():
        print(f"   ÷{row['Divisor']:>5}: {row['Annualized_Return']:>5.1f}% annual, ${row['Final_Capital']/1000000:>6.1f}M final")

if __name__ == "__main__":
    df = create_ultimate_comparison()
    print_ultimate_analysis(df)
    print(f"\n📁 Files created:")
    print(f"   - ULTIMATE_POSITION_SIZING_ANALYSIS.png")
    print(f"   - ULTIMATE_COMPARISON.csv")
