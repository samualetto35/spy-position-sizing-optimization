import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle
import warnings
warnings.filterwarnings('ignore')

def get_spy_data_2004_2025():
    """
    Get SPY data from 2004-2025
    """
    print("Fetching SPY data from 2004-2025...")
    
    start_date = datetime(2004, 1, 1)
    end_date = datetime(2025, 3, 31)
    
    spy = yf.download("SPY", start=start_date.strftime('%Y-%m-%d'), 
                      end=end_date.strftime('%Y-%m-%d'), progress=False)
    spy.reset_index(inplace=True)
    
    # Handle multi-level columns
    if isinstance(spy.columns, pd.MultiIndex):
        new_columns = []
        for col in spy.columns:
            if col[0] == 'Date':
                new_columns.append('Date')
            else:
                new_columns.append(col[0])
        spy.columns = new_columns
    
    spy['Date'] = pd.to_datetime(spy['Date'])
    return spy

def get_return_schedule():
    """
    Return schedule for 45-day strategy
    """
    return {
        1: 787.2, 3: 773.6, 5: 760.0, 8: 740.0, 10: 725.6,
        12: 712.0, 15: 690.4, 17: 675.2, 19: 660.8, 22: 638.4,
        24: 622.4, 26: 607.2, 29: 583.2, 31: 566.4, 33: 550.4,
        36: 525.6, 37: 517.6, 40: 495.2, 43: 478.4, 44: 473.6, 45: 473.6
    }

def get_return_for_day(day_reached, return_schedule):
    """
    Get return percentage for specific day
    """
    if day_reached is None:
        return -100.0  # 100% loss if target not reached
    
    available_days = sorted(return_schedule.keys())
    
    if day_reached <= available_days[0]:
        return return_schedule[available_days[0]]
    elif day_reached >= available_days[-1]:
        return return_schedule[available_days[-1]]
    else:
        closest_day = min(available_days, key=lambda x: abs(x - day_reached))
        return return_schedule[closest_day]

def spy_45day_6percent_analysis(spy_data, return_schedule):
    """
    Analysis for 45-day 6% strategy with modified parameters:
    - Position size = capital / 350 (instead of 250)
    - Position updated every 2 months (instead of 6 months)
    """
    print(f"Running 45-day 6% strategy analysis on {len(spy_data)} trading days...")
    print("Modified parameters:")
    print("- Position Size = Capital ÷ 350 (more conservative)")
    print("- Position updated every 2 months (more frequent rebalancing)")
    
    # Initialize tracking
    current_capital = 100000  # Start with $100,000
    position_size = current_capital / 350  # Modified: /350 instead of /250
    last_position_update = spy_data.iloc[0]['Date']
    all_trades = []
    
    print(f"Initial capital: ${current_capital:,.0f}")
    print(f"Initial position size: ${position_size:.0f} ({(position_size/current_capital)*100:.2f}% of capital)")
    
    for i in range(len(spy_data)):
        if i % 500 == 0:
            print(f"Processing day {i+1} of {len(spy_data)} ({((i+1)/len(spy_data)*100):.1f}%)")
        
        trade_date = spy_data.iloc[i]['Date']
        open_price = spy_data.iloc[i]['Open']
        high_price = spy_data.iloc[i]['High']
        low_price = spy_data.iloc[i]['Low']
        close_price = spy_data.iloc[i]['Close']
        volume = spy_data.iloc[i]['Volume']
        target_price = open_price * 1.06  # 6% increase target
        
        # Check if we need to update position size (every 2 months instead of 6)
        months_since_update = (trade_date - last_position_update).days / 30.44
        position_updated = False
        
        if months_since_update >= 2:  # Modified: 2 months instead of 6
            position_size = current_capital / 350  # Modified: /350 instead of /250
            last_position_update = trade_date
            position_updated = True
        
        # Look ahead 45 calendar days
        end_date = trade_date + timedelta(days=45)
        future_mask = (spy_data['Date'] > trade_date) & (spy_data['Date'] <= end_date)
        future_data = spy_data[future_mask].copy()
        
        # Check if target was hit
        target_hit = False
        hit_date = None
        hit_day = None
        hit_high = None
        hit_price = None
        
        for _, future_row in future_data.iterrows():
            if future_row['High'] >= target_price:
                target_hit = True
                hit_date = future_row['Date']
                hit_day = (hit_date - trade_date).days
                hit_high = future_row['High']
                hit_price = target_price
                break
        
        # Calculate return and P&L
        if target_hit:
            return_percentage = get_return_for_day(hit_day, return_schedule)
            profit_loss = position_size * (return_percentage / 100)
        else:
            return_percentage = -100.0
            profit_loss = -position_size
            hit_day = None
            hit_date = None
            hit_price = None
        
        # Update capital
        capital_before = current_capital
        current_capital += profit_loss
        capital_growth_pct = (profit_loss / capital_before) * 100
        
        # Record trade
        trade_record = {
            'Date': trade_date,
            'Year': int(trade_date.year),
            'Month': int(trade_date.month),
            'Day_of_Week': trade_date.strftime('%A'),
            'Open_Price': float(round(open_price, 2)),
            'High_Price': float(round(high_price, 2)),
            'Low_Price': float(round(low_price, 2)),
            'Close_Price': float(round(close_price, 2)),
            'Volume': int(volume),
            'Target_Price': float(round(target_price, 2)),
            'Target_Increase_Needed': float(round(target_price - open_price, 2)),
            'Target_Percent_Needed': float(6.0),
            'Capital_Before': float(round(capital_before, 0)),
            'Position_Size': float(round(position_size, 0)),
            'Position_Percent_of_Capital': float(round((position_size / capital_before) * 100, 3)),
            'Target_Hit': bool(target_hit),
            'Hit_Date': hit_date,
            'Days_to_Hit': int(hit_day) if hit_day is not None else None,
            'Hit_Price': float(round(hit_price, 2)) if hit_price else None,
            'Win_Lose': 'WIN' if target_hit else 'LOSS',
            'Return_Percentage': float(round(return_percentage, 1)),
            'Profit_Loss': float(round(profit_loss, 0)),
            'Capital_After': float(round(current_capital, 0)),
            'Capital_Growth_Percent': float(round(capital_growth_pct, 2)),
            'Position_Updated': bool(position_updated),
            'Trade_Number': int(i + 1)
        }
        all_trades.append(trade_record)
        
        # Stop if capital is depleted
        if current_capital <= 0:
            print(f"Strategy stopped - capital depleted on {trade_date.strftime('%Y-%m-%d')}")
            break
    
    return pd.DataFrame(all_trades)

def calculate_additional_metrics(trades_df):
    """
    Calculate additional running metrics
    """
    print("Calculating additional metrics...")
    
    # Running statistics
    trades_df['Cumulative_Trades'] = range(1, len(trades_df) + 1)
    trades_df['Cumulative_Wins'] = trades_df['Target_Hit'].cumsum()
    trades_df['Cumulative_Losses'] = trades_df['Cumulative_Trades'] - trades_df['Cumulative_Wins']
    trades_df['Running_Win_Rate'] = (trades_df['Cumulative_Wins'] / trades_df['Cumulative_Trades']) * 100
    trades_df['Running_Total_Return'] = ((trades_df['Capital_After'] / 100000) - 1) * 100
    
    # Daily returns for risk metrics
    trades_df['Daily_Return'] = trades_df['Capital_Growth_Percent'] / 100
    trades_df['Running_Mean_Return'] = trades_df['Daily_Return'].expanding().mean()
    trades_df['Running_Std_Return'] = trades_df['Daily_Return'].expanding().std()
    
    # Sharpe ratio (assuming 0% risk-free rate for simplicity)
    trades_df['Running_Sharpe'] = np.where(
        trades_df['Running_Std_Return'] > 0,
        trades_df['Running_Mean_Return'] / trades_df['Running_Std_Return'],
        np.nan
    )
    
    # Maximum drawdown
    trades_df['Running_Peak'] = trades_df['Capital_After'].expanding().max()
    trades_df['Running_Drawdown'] = (trades_df['Capital_After'] - trades_df['Running_Peak']) / trades_df['Running_Peak']
    trades_df['Running_Max_Drawdown'] = trades_df['Running_Drawdown'].expanding().min()
    
    # Volatility (annualized)
    trades_df['Running_Volatility'] = trades_df['Running_Std_Return'] * np.sqrt(252)
    
    # Calculate annualized return
    total_years = (trades_df.iloc[-1]['Date'] - trades_df.iloc[0]['Date']).days / 365.25
    final_capital = trades_df.iloc[-1]['Capital_After']
    initial_capital = 100000
    trades_df['Annualized_Return'] = ((final_capital / initial_capital) ** (1 / total_years) - 1) * 100
    
    return trades_df

def create_comprehensive_charts(trades_df):
    """
    Create comprehensive charts showing strategy performance
    """
    print("Creating comprehensive charts...")
    
    # Set up the plotting style
    plt.style.use('default')
    fig = plt.figure(figsize=(20, 24))
    
    # Convert dates for plotting
    dates = pd.to_datetime(trades_df['Date'])
    
    # 1. Capital Evolution (Improved)
    ax1 = plt.subplot(4, 2, 1)
    plt.plot(dates, trades_df['Capital_After'], linewidth=2.5, color='darkblue', alpha=0.9)
    plt.axhline(y=100000, color='red', linestyle='--', alpha=0.8, linewidth=2, label='Initial Capital ($100K)')
    
    # Add milestone lines
    for milestone in [1000000, 10000000, 100000000]:
        if trades_df['Capital_After'].max() > milestone:
            plt.axhline(y=milestone, color='green', linestyle=':', alpha=0.6, linewidth=1)
            plt.text(dates.iloc[len(dates)//2], milestone*1.1, f'${milestone/1000000:.0f}M', 
                    fontsize=9, color='green', alpha=0.8)
    
    plt.title('Capital Evolution (45-day 6% Strategy)', fontsize=14, fontweight='bold')
    plt.ylabel('Capital ($)', fontsize=12)
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=10)
    
    # Format y-axis to show millions/billions
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000000:.1f}M' if x >= 1000000 else f'${x/1000:.0f}K'))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax1.xaxis.set_major_locator(mdates.YearLocator(2))
    
    # 2. Running Win Rate
    ax2 = plt.subplot(4, 2, 2)
    plt.plot(dates, trades_df['Running_Win_Rate'], linewidth=2, color='green', alpha=0.8)
    plt.title('Running Win Rate', fontsize=14, fontweight='bold')
    plt.ylabel('Win Rate (%)')
    plt.grid(True, alpha=0.3)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax2.xaxis.set_major_locator(mdates.YearLocator(2))
    
    # 3. Position Size Evolution
    ax3 = plt.subplot(4, 2, 3)
    plt.plot(dates, trades_df['Position_Size'], linewidth=2, color='orange', alpha=0.8)
    plt.title('Position Size Evolution (Capital ÷ 350)', fontsize=14, fontweight='bold')
    plt.ylabel('Position Size ($)')
    plt.yscale('log')
    plt.grid(True, alpha=0.3)
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax3.xaxis.set_major_locator(mdates.YearLocator(2))
    
    # 4. Drawdown from Recent High
    ax4 = plt.subplot(4, 2, 4)
    plt.fill_between(dates, trades_df['Running_Drawdown'] * 100, 0, 
                     alpha=0.7, color='red', label='Drawdown')
    plt.plot(dates, trades_df['Running_Drawdown'] * 100, linewidth=2, color='darkred', alpha=0.9)
    plt.axhline(y=0, color='black', linestyle='-', alpha=0.5, linewidth=1)
    plt.title('Drawdown from Recent High', fontsize=14, fontweight='bold')
    plt.ylabel('Drawdown (%)')
    plt.grid(True, alpha=0.3)
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax4.xaxis.set_major_locator(mdates.YearLocator(2))
    
    # Add annotations for major drawdown periods
    min_drawdown = trades_df['Running_Drawdown'].min() * 100
    min_drawdown_date = trades_df.loc[trades_df['Running_Drawdown'].idxmin(), 'Date']
    plt.annotate(f'Max DD: {min_drawdown:.1f}%', 
                xy=(min_drawdown_date, min_drawdown), 
                xytext=(min_drawdown_date, min_drawdown + 10),
                arrowprops=dict(arrowstyle='->', color='black', alpha=0.7),
                fontsize=9, ha='center')
    
    # 5. Annual Returns by Year
    ax5 = plt.subplot(4, 2, 5)
    
    # Calculate annual returns
    yearly_returns = []
    yearly_labels = []
    
    for year in sorted(trades_df['Year'].unique()):
        year_data = trades_df[trades_df['Year'] == year]
        if len(year_data) > 0:
            start_capital = year_data.iloc[0]['Capital_Before']
            end_capital = year_data.iloc[-1]['Capital_After']
            annual_return = ((end_capital / start_capital) - 1) * 100
            yearly_returns.append(annual_return)
            yearly_labels.append(str(year))
    
    # Create bar chart
    bars = plt.bar(yearly_labels, yearly_returns, alpha=0.7, color='skyblue', edgecolor='darkblue')
    plt.title('Annual Returns by Year', fontsize=14, fontweight='bold')
    plt.ylabel('Annual Return (%)')
    plt.xlabel('Year')
    plt.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45)
    
    # Color bars based on positive/negative returns
    for i, (bar, ret) in enumerate(zip(bars, yearly_returns)):
        if ret >= 0:
            bar.set_color('lightgreen')
            bar.set_edgecolor('darkgreen')
        else:
            bar.set_color('lightcoral')
            bar.set_edgecolor('darkred')
        
        # Add value labels on bars
        plt.text(bar.get_x() + bar.get_width()/2, 
                bar.get_height() + (max(yearly_returns) * 0.01 if ret >= 0 else min(yearly_returns) * 0.01),
                f'{ret:.0f}%', ha='center', va='bottom' if ret >= 0 else 'top', fontsize=8)
    
    # 6. Annual Win Rate by Year
    ax6 = plt.subplot(4, 2, 6)
    yearly_stats = trades_df.groupby('Year').agg({
        'Target_Hit': ['sum', 'count']
    }).round(2)
    yearly_stats.columns = ['Wins', 'Total_Trades']
    yearly_stats['Win_Rate'] = (yearly_stats['Wins'] / yearly_stats['Total_Trades']) * 100
    
    years = yearly_stats.index
    win_rates = yearly_stats['Win_Rate']
    bars = plt.bar(years, win_rates, alpha=0.7, color='lightblue', edgecolor='darkblue')
    plt.title('Annual Win Rate by Year', fontsize=14, fontweight='bold')
    plt.ylabel('Win Rate (%)')
    plt.xlabel('Year')
    plt.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar, rate in zip(bars, win_rates):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{rate:.1f}%', ha='center', va='bottom', fontsize=8)
    
    # 7. Monthly Distribution of Wins
    ax7 = plt.subplot(4, 2, 7)
    monthly_stats = trades_df.groupby('Month').agg({
        'Target_Hit': ['sum', 'count']
    }).round(2)
    monthly_stats.columns = ['Wins', 'Total_Trades']
    monthly_stats['Win_Rate'] = (monthly_stats['Wins'] / monthly_stats['Total_Trades']) * 100
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    month_win_rates = [monthly_stats.loc[i, 'Win_Rate'] if i in monthly_stats.index else 0 
                       for i in range(1, 13)]
    
    bars = plt.bar(months, month_win_rates, alpha=0.7, color='lightgreen', edgecolor='darkgreen')
    plt.title('Monthly Win Rate Distribution', fontsize=14, fontweight='bold')
    plt.ylabel('Win Rate (%)')
    plt.xlabel('Month')
    plt.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45)
    
    # 8. Position Percentage of Capital
    ax8 = plt.subplot(4, 2, 8)
    plt.plot(dates, trades_df['Position_Percent_of_Capital'], linewidth=2, color='purple', alpha=0.8)
    plt.title('Position Size as % of Capital (Target: ~0.29%)', fontsize=14, fontweight='bold')
    plt.ylabel('Position % of Capital')
    plt.grid(True, alpha=0.3)
    ax8.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax8.xaxis.set_major_locator(mdates.YearLocator(2))
    
    plt.tight_layout()
    plt.savefig('/Users/a.sametyildiz/Desktop/spy_option2/spy_45day_6percent_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    return yearly_stats, monthly_stats

def generate_summary_statistics(trades_df, yearly_stats, monthly_stats):
    """
    Generate comprehensive summary statistics
    """
    print("Generating summary statistics...")
    
    total_trades = len(trades_df)
    total_wins = trades_df['Target_Hit'].sum()
    total_losses = total_trades - total_wins
    overall_win_rate = (total_wins / total_trades) * 100
    
    initial_capital = 100000
    final_capital = trades_df.iloc[-1]['Capital_After']
    total_return = ((final_capital / initial_capital) - 1) * 100
    
    # Calculate annualized return
    total_years = (trades_df.iloc[-1]['Date'] - trades_df.iloc[0]['Date']).days / 365.25
    annualized_return = ((final_capital / initial_capital) ** (1 / total_years) - 1) * 100
    
    winning_trades = trades_df[trades_df['Target_Hit'] == True]
    losing_trades = trades_df[trades_df['Target_Hit'] == False]
    
    avg_win = winning_trades['Profit_Loss'].mean() if len(winning_trades) > 0 else 0
    avg_loss = losing_trades['Profit_Loss'].mean() if len(losing_trades) > 0 else 0
    
    max_win = winning_trades['Profit_Loss'].max() if len(winning_trades) > 0 else 0
    max_loss = losing_trades['Profit_Loss'].min() if len(losing_trades) > 0 else 0
    
    final_sharpe = trades_df.iloc[-1]['Running_Sharpe'] if pd.notna(trades_df.iloc[-1]['Running_Sharpe']) else 0
    final_max_dd = trades_df.iloc[-1]['Running_Max_Drawdown'] * 100
    
    # Calculate SPY buy and hold return
    initial_spy_price = trades_df.iloc[0]['Open_Price']
    final_spy_price = trades_df.iloc[-1]['Close_Price']
    spy_return = ((final_spy_price / initial_spy_price) - 1) * 100
    spy_annualized = ((final_spy_price / initial_spy_price) ** (1 / total_years) - 1) * 100
    
    # Create summary dictionary
    summary = {
        'Strategy': '45-day 6% with Capital/350 and 2-month rebalancing',
        'Analysis_Period': f"{trades_df.iloc[0]['Date'].strftime('%Y-%m-%d')} to {trades_df.iloc[-1]['Date'].strftime('%Y-%m-%d')}",
        'Total_Years': round(total_years, 1),
        'Total_Trading_Days': total_trades,
        'Total_Wins': total_wins,
        'Total_Losses': total_losses,
        'Overall_Win_Rate_Percent': round(overall_win_rate, 2),
        'Initial_Capital': initial_capital,
        'Final_Capital': round(final_capital, 0),
        'Total_Return_Percent': round(total_return, 2),
        'Annualized_Return_Percent': round(annualized_return, 2),
        'SPY_Buy_Hold_Return_Percent': round(spy_return, 2),
        'SPY_Annualized_Return_Percent': round(spy_annualized, 2),
        'Strategy_vs_SPY_Outperformance': round(total_return - spy_return, 2),
        'Average_Win_Amount': round(avg_win, 0),
        'Average_Loss_Amount': round(avg_loss, 0),
        'Maximum_Win': round(max_win, 0),
        'Maximum_Loss': round(max_loss, 0),
        'Win_Loss_Ratio': round(abs(avg_win / avg_loss), 2) if avg_loss != 0 else 0,
        'Final_Sharpe_Ratio': round(final_sharpe, 3),
        'Maximum_Drawdown_Percent': round(final_max_dd, 2),
        'Average_Position_Size_Percent': round(trades_df['Position_Percent_of_Capital'].mean(), 3),
        'Best_Year_Win_Rate': f"{yearly_stats['Win_Rate'].max():.1f}% ({yearly_stats['Win_Rate'].idxmax()})",
        'Worst_Year_Win_Rate': f"{yearly_stats['Win_Rate'].min():.1f}% ({yearly_stats['Win_Rate'].idxmin()})"
    }
    
    return summary

def main():
    """
    Main function for 45-day 6% strategy analysis with modified parameters
    """
    print("🚀 SPY 45-DAY 6% STRATEGY ANALYSIS (MODIFIED PARAMETERS)")
    print("="*80)
    print("📊 Strategy Parameters:")
    print("   - Target: 6% SPY increase within 45 calendar days")
    print("   - Position Size: Capital ÷ 350 (instead of ÷ 250)")
    print("   - Rebalancing: Every 2 months (instead of 6 months)")
    print("   - Period: 2004-2025")
    print("="*80)
    
    # Get data
    spy_data = get_spy_data_2004_2025()
    return_schedule = get_return_schedule()
    
    print(f"Data loaded: {len(spy_data)} trading days")
    print(f"Period: {spy_data.iloc[0]['Date'].strftime('%Y-%m-%d')} to {spy_data.iloc[-1]['Date'].strftime('%Y-%m-%d')}")
    
    # Run analysis
    trades_df = spy_45day_6percent_analysis(spy_data, return_schedule)
    
    if len(trades_df) > 0:
        # Calculate additional metrics
        trades_df = calculate_additional_metrics(trades_df)
        
        # Create charts and get yearly/monthly stats
        yearly_stats, monthly_stats = create_comprehensive_charts(trades_df)
        
        # Generate summary statistics
        summary = generate_summary_statistics(trades_df, yearly_stats, monthly_stats)
        
        # Save detailed CSV with proper number formatting
        csv_filename = '/Users/a.sametyildiz/Desktop/spy_option2/spy_45day_6percent_trades.csv'
        
        # Ensure all numeric columns are properly formatted
        numeric_columns = [
            'Year', 'Month', 'Open_Price', 'High_Price', 'Low_Price', 'Close_Price', 'Volume',
            'Target_Price', 'Target_Increase_Needed', 'Target_Percent_Needed', 'Capital_Before',
            'Position_Size', 'Position_Percent_of_Capital', 'Days_to_Hit', 'Hit_Price',
            'Return_Percentage', 'Profit_Loss', 'Capital_After', 'Capital_Growth_Percent',
            'Trade_Number', 'Cumulative_Trades', 'Cumulative_Wins', 'Cumulative_Losses',
            'Running_Win_Rate', 'Running_Total_Return', 'Daily_Return', 'Running_Mean_Return',
            'Running_Std_Return', 'Running_Sharpe', 'Running_Drawdown', 'Running_Max_Drawdown',
            'Running_Volatility', 'Annualized_Return'
        ]
        
        # Convert to proper numeric types
        for col in numeric_columns:
            if col in trades_df.columns:
                trades_df[col] = pd.to_numeric(trades_df[col], errors='coerce')
        
        # Save with proper formatting
        trades_df.to_csv(csv_filename, index=False, float_format='%.6f')
        print(f"\nDetailed trades saved to: {csv_filename}")
        
        # Save yearly statistics
        yearly_filename = '/Users/a.sametyildiz/Desktop/spy_option2/yearly_45day_6percent_statistics.csv'
        yearly_stats.to_csv(yearly_filename)
        print(f"Yearly statistics saved to: {yearly_filename}")
        
        # Save monthly statistics
        monthly_filename = '/Users/a.sametyildiz/Desktop/spy_option2/monthly_45day_6percent_statistics.csv'
        monthly_stats.to_csv(monthly_filename)
        print(f"Monthly statistics saved to: {monthly_filename}")
        
        # Save summary statistics
        summary_df = pd.DataFrame([summary])
        summary_filename = '/Users/a.sametyildiz/Desktop/spy_option2/strategy_45day_6percent_summary.csv'
        summary_df.to_csv(summary_filename, index=False)
        print(f"Summary statistics saved to: {summary_filename}")
        
        # Print key results
        print(f"\n{'='*80}")
        print("KEY RESULTS SUMMARY")
        print(f"{'='*80}")
        print(f"Strategy: {summary['Strategy']}")
        print(f"Analysis Period: {summary['Analysis_Period']}")
        print(f"Total Years: {summary['Total_Years']}")
        print(f"Total Trades: {summary['Total_Trading_Days']:,}")
        print(f"Win Rate: {summary['Overall_Win_Rate_Percent']:.1f}%")
        print(f"Total Return: {summary['Total_Return_Percent']:,.1f}%")
        print(f"Annualized Return: {summary['Annualized_Return_Percent']:.1f}%")
        print(f"SPY Buy & Hold Total: {summary['SPY_Buy_Hold_Return_Percent']:.1f}%")
        print(f"SPY Annualized: {summary['SPY_Annualized_Return_Percent']:.1f}%")
        print(f"Strategy Outperformance: {summary['Strategy_vs_SPY_Outperformance']:+,.1f}%")
        print(f"Final Capital: ${summary['Final_Capital']:,.0f}")
        print(f"Sharpe Ratio: {summary['Final_Sharpe_Ratio']:.3f}")
        print(f"Maximum Drawdown: {summary['Maximum_Drawdown_Percent']:.2f}%")
        print(f"Average Position Size: {summary['Average_Position_Size_Percent']:.3f}% of capital")
        
        print(f"\nCharts saved to: spy_45day_6percent_analysis.png")
        
        # Comparison with original strategy
        print(f"\n{'='*80}")
        print("STRATEGY COMPARISON NOTES")
        print(f"{'='*80}")
        print("Modified Parameters vs Original:")
        print("1. Position Size: Capital ÷ 350 (vs ÷ 250) = More conservative")
        print("2. Rebalancing: Every 2 months (vs 6 months) = More frequent")
        print("3. Expected Impact: Lower volatility, potentially smoother returns")
        print("4. Trade-off: Lower potential returns but reduced risk per trade")
    
    else:
        print("No trades generated - check data and parameters")

if __name__ == "__main__":
    main()
