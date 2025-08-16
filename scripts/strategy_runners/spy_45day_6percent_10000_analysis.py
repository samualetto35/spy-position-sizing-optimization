import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import warnings
warnings.filterwarnings('ignore')

def get_spy_data_2004_2025():
    """Get SPY data from 2004-2025"""
    print("Fetching SPY data from 2004-2025...")
    start_date = datetime(2004, 1, 1)
    end_date = datetime(2025, 3, 31)
    spy = yf.download("SPY", start=start_date.strftime('%Y-%m-%d'), 
                      end=end_date.strftime('%Y-%m-%d'), progress=False)
    spy.reset_index(inplace=True)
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
    """Return schedule for 45-day strategy"""
    return {
        1: 787.2, 3: 773.6, 5: 760.0, 8: 740.0, 10: 725.6,
        12: 712.0, 15: 690.4, 17: 675.2, 19: 660.8, 22: 638.4,
        24: 622.4, 26: 607.2, 29: 583.2, 31: 566.4, 33: 550.4,
        36: 525.6, 37: 517.6, 40: 495.2, 43: 478.4, 44: 473.6, 45: 473.6
    }

def get_return_for_day(day_reached, return_schedule):
    """Get return percentage for specific day"""
    if day_reached is None:
        return -100.0
    available_days = sorted(return_schedule.keys())
    if day_reached <= available_days[0]:
        return return_schedule[available_days[0]]
    elif day_reached >= available_days[-1]:
        return return_schedule[available_days[-1]]
    else:
        closest_day = min(available_days, key=lambda x: abs(x - day_reached))
        return return_schedule[closest_day]

def run_strategy_analysis(spy_data, return_schedule, position_divisor):
    """Run strategy analysis with specified position divisor"""
    print(f"Running analysis with position size = Capital ÷ {position_divisor}")
    
    current_capital = 100000
    position_size = current_capital / position_divisor
    last_position_update = spy_data.iloc[0]['Date']
    all_trades = []
    
    print(f"Initial capital: ${current_capital:,.0f}")
    print(f"Initial position size: ${position_size:.0f} ({(position_size/current_capital)*100:.4f}% of capital)")
    
    for i in range(len(spy_data)):
        if i % 1000 == 0:
            print(f"Processing day {i+1} of {len(spy_data)} ({((i+1)/len(spy_data)*100):.1f}%)")
        
        trade_date = spy_data.iloc[i]['Date']
        open_price = spy_data.iloc[i]['Open']
        close_price = spy_data.iloc[i]['Close']
        volume = spy_data.iloc[i]['Volume']
        target_price = open_price * 1.06
        
        # Update position size every 2 months
        months_since_update = (trade_date - last_position_update).days / 30.44
        position_updated = False
        if months_since_update >= 2:
            position_size = current_capital / position_divisor
            last_position_update = trade_date
            position_updated = True
        
        # Look ahead 45 days
        end_date = trade_date + timedelta(days=45)
        future_mask = (spy_data['Date'] > trade_date) & (spy_data['Date'] <= end_date)
        future_data = spy_data[future_mask].copy()
        
        # Check if target was hit
        target_hit = False
        hit_day = None
        for _, future_row in future_data.iterrows():
            if future_row['High'] >= target_price:
                target_hit = True
                hit_day = (future_row['Date'] - trade_date).days
                break
        
        # Calculate P&L
        if target_hit:
            return_percentage = get_return_for_day(hit_day, return_schedule)
            profit_loss = position_size * (return_percentage / 100)
        else:
            return_percentage = -100.0
            profit_loss = -position_size
        
        capital_before = current_capital
        current_capital += profit_loss
        
        # Record trade
        trade_record = {
            'Date': trade_date,
            'Year': int(trade_date.year),
            'Capital_Before': float(capital_before),
            'Position_Size': float(position_size),
            'Position_Percent': float((position_size / capital_before) * 100),
            'Target_Hit': bool(target_hit),
            'Days_to_Hit': int(hit_day) if hit_day is not None else None,
            'Return_Percentage': float(return_percentage),
            'Profit_Loss': float(profit_loss),
            'Capital_After': float(current_capital),
            'Position_Updated': bool(position_updated),
            'Trade_Number': int(i + 1)
        }
        all_trades.append(trade_record)
        
        if current_capital <= 0:
            print(f"Strategy stopped - capital depleted on {trade_date.strftime('%Y-%m-%d')}")
            break
    
    return pd.DataFrame(all_trades)

def calculate_metrics(trades_df, position_divisor):
    """Calculate key metrics"""
    trades_df['Running_Total_Return'] = ((trades_df['Capital_After'] / 100000) - 1) * 100
    trades_df['Daily_Return'] = trades_df['Profit_Loss'] / trades_df['Capital_Before']
    trades_df['Running_Peak'] = trades_df['Capital_After'].expanding().max()
    trades_df['Running_Drawdown'] = (trades_df['Capital_After'] - trades_df['Running_Peak']) / trades_df['Running_Peak']
    trades_df['Running_Max_Drawdown'] = trades_df['Running_Drawdown'].expanding().min()
    
    # Calculate metrics
    total_trades = len(trades_df)
    total_wins = trades_df['Target_Hit'].sum()
    win_rate = (total_wins / total_trades) * 100
    final_capital = trades_df.iloc[-1]['Capital_After']
    total_return = ((final_capital / 100000) - 1) * 100
    
    # Annualized return
    total_years = (trades_df.iloc[-1]['Date'] - trades_df.iloc[0]['Date']).days / 365.25
    annualized_return = ((final_capital / 100000) ** (1 / total_years) - 1) * 100
    
    # Sharpe ratio
    mean_daily_return = trades_df['Daily_Return'].mean()
    std_daily_return = trades_df['Daily_Return'].std()
    sharpe_ratio = (mean_daily_return / std_daily_return) * np.sqrt(252) if std_daily_return > 0 else 0
    
    # Max drawdown
    max_drawdown = trades_df['Running_Max_Drawdown'].min() * 100
    
    return {
        'Position_Divisor': position_divisor,
        'Position_Percent': trades_df['Position_Percent'].mean(),
        'Total_Trades': total_trades,
        'Total_Wins': total_wins,
        'Win_Rate': win_rate,
        'Final_Capital': final_capital,
        'Total_Return': total_return,
        'Annualized_Return': annualized_return,
        'Sharpe_Ratio': sharpe_ratio,
        'Max_Drawdown': max_drawdown,
        'Total_Years': total_years
    }

def main():
    """Main function for /10000 analysis"""
    print("🚀 SPY 45-DAY 6% STRATEGY - MINIMAL RISK (/10000)")
    print("="*80)
    
    spy_data = get_spy_data_2004_2025()
    return_schedule = get_return_schedule()
    
    # Run analysis for /10000
    trades_df = run_strategy_analysis(spy_data, return_schedule, 10000)
    
    if len(trades_df) > 0:
        # Calculate metrics
        metrics = calculate_metrics(trades_df, 10000)
        
        # Save results
        trades_df.to_csv('/Users/a.sametyildiz/Desktop/spy_option2/spy_10000_trades.csv', index=False)
        
        # Create summary
        summary_df = pd.DataFrame([metrics])
        summary_df.to_csv('/Users/a.sametyildiz/Desktop/spy_option2/summary_10000.csv', index=False)
        
        # Print results
        print(f"\n{'='*60}")
        print("RESULTS SUMMARY - /10000")
        print(f"{'='*60}")
        print(f"Position Size: {metrics['Position_Percent']:.4f}% of capital")
        print(f"Win Rate: {metrics['Win_Rate']:.1f}%")
        print(f"Final Capital: ${metrics['Final_Capital']:,.0f}")
        print(f"Total Return: {metrics['Total_Return']:,.1f}%")
        print(f"Annualized Return: {metrics['Annualized_Return']:.1f}%")
        print(f"Sharpe Ratio: {metrics['Sharpe_Ratio']:.3f}")
        print(f"Max Drawdown: {metrics['Max_Drawdown']:.2f}%")
        
        print(f"\nFiles saved:")
        print(f"- spy_10000_trades.csv")
        print(f"- summary_10000.csv")

if __name__ == "__main__":
    main()
