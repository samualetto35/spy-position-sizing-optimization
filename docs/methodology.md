# 📖 Methodology - SPY Options Position Sizing Optimization

## 🎯 **Research Objective**

Determine the optimal position sizing for SPY options strategies by testing 6 different position size methodologies across 21+ years of market data.

## 📊 **Strategy Framework**

### **Core Strategy Rules**
1. **Target**: 6% SPY price increase within 45 calendar days
2. **Entry**: Every trading day (no filtering)
3. **Exit**: Target hit = profit, target missed = total loss
4. **Lookback**: Check future 45 calendar days for target achievement
5. **Rebalancing**: Position size updated every 2 months (except original strategy: 6 months)

### **Position Sizing Variants**
- **÷250**: Original aggressive approach (0.400% of capital)
- **÷350**: Optimized approach (0.279% of capital) 
- **÷550**: Conservative approach (0.179% of capital)
- **÷1000**: Extreme conservative (0.099% of capital)
- **÷2500**: Hyper conservative (0.040% of capital)
- **÷10000**: Minimal risk (0.010% of capital)

## 📈 **Return Schedule (Theoretical)**

Based on days to reach target:
- **Day 1**: 787.2% return
- **Day 5**: 760.0% return  
- **Day 15**: 690.4% return
- **Day 30**: 583.2% return
- **Day 44**: 473.6% return
- **Miss**: -100% (total loss)

*Note: These returns are theoretical and unrealistic for real options.*

## 🔢 **Mathematical Framework**

### **Position Size Calculation**
```
Position Size = Current Capital ÷ Position Divisor
```

### **Profit/Loss Calculation**
```
If Target Hit:
  Profit = Position Size × Return Percentage
  
If Target Missed:
  Loss = Position Size × 100% (total position loss)
```

### **Capital Update**
```
New Capital = Old Capital + Profit/Loss
```

### **Rebalancing Logic**
```
If (Current Date - Last Update) >= 2 months:
  Position Size = Current Capital ÷ Position Divisor
  Last Update = Current Date
```

## 📊 **Data Sources & Period**

### **Data Source**
- **Yahoo Finance** via `yfinance` library
- **SPY ETF** daily OHLCV data
- **Period**: January 1, 2004 to March 31, 2025
- **Total**: 5,344 trading days across 21.2 years

### **Market Events Covered**
- 2008 Financial Crisis
- 2020 COVID-19 Pandemic  
- 2022 Inflation Crisis
- Various market cycles and volatility regimes

## 📈 **Target Detection Logic**

### **45-Day Lookforward**
```python
end_date = trade_date + timedelta(days=45)
future_data = spy_data[(spy_data['Date'] > trade_date) & 
                       (spy_data['Date'] <= end_date)]

target_price = open_price * 1.06
target_hit = any(future_data['High'] >= target_price)
```

### **Days to Hit Calculation**
```python
for future_day in future_data:
    if future_day['High'] >= target_price:
        days_to_hit = (future_day['Date'] - trade_date).days
        break
```

## 📊 **Risk Metrics Calculation**

### **Sharpe Ratio**
```
Sharpe = (Mean Daily Return / Std Daily Return) × √252
```

### **Maximum Drawdown**
```
Running Peak = Expanding Maximum of Capital
Drawdown = (Capital - Running Peak) / Running Peak
Max Drawdown = Minimum of All Drawdowns
```

### **Annualized Return**
```
Annualized Return = (Final Capital / Initial Capital)^(1/Years) - 1
```

## 🔍 **Analysis Approach**

### **1. Individual Strategy Analysis**
- Run each position sizing variant independently
- Calculate complete performance metrics
- Generate individual visualizations

### **2. Comparative Analysis** 
- Compare all 6 strategies side-by-side
- Identify optimal strategies for different objectives
- Analyze risk-return tradeoffs

### **3. Optimization Discovery**
- Find position sizing sweet spots
- Understand diminishing returns thresholds
- Identify risk-adjusted optimal points

## ⚠️ **Assumptions & Limitations**

### **Key Assumptions**
1. **Perfect Execution**: No slippage or market impact
2. **No Transaction Costs**: Trades executed at zero cost
3. **Unlimited Liquidity**: Any position size executable
4. **Perfect Information**: Future data used for backtesting
5. **Theoretical Returns**: Option return schedule unrealistic

### **Major Limitations**
1. **Return Schedule**: 787% returns impossible in real markets
2. **Market Impact**: Large positions would affect prices
3. **Liquidity Constraints**: Real markets have position limits
4. **Transaction Costs**: Would reduce actual returns significantly
5. **Bid-Ask Spreads**: Not accounted for in analysis

### **Real-World Adjustments Needed**
- Realistic option returns (50-150% maximum)
- Transaction cost inclusion (~$5-10 per trade)
- Position size caps for liquidity
- Market impact modeling
- Bid-ask spread considerations

## 🎯 **Validation Methods**

### **Consistency Checks**
- Verify win rates across all strategies (~23.2%)
- Confirm mathematical relationships
- Validate compound growth calculations

### **Sensitivity Analysis**
- Test different rebalancing frequencies
- Analyze impact of position sizing changes
- Evaluate market period dependencies

### **Robustness Testing**
- Check performance across different market regimes
- Validate during high/low volatility periods
- Test strategy persistence over time

## 📊 **Output Metrics**

### **Performance Metrics**
- Final Capital
- Total Return %
- Annualized Return %
- Win Rate %
- Average Win/Loss Amounts

### **Risk Metrics**
- Sharpe Ratio
- Maximum Drawdown %
- Volatility (Annualized)
- Value at Risk (95%)
- Sortino Ratio

### **Operational Metrics**
- Position Size Evolution
- Rebalancing Frequency Impact
- Capital Growth Trajectory
- Risk-Adjusted Return Ratios

---

*This methodology provides a comprehensive framework for position sizing optimization while acknowledging the theoretical nature of the return assumptions.*
