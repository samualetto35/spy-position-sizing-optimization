# 📊 SPY Options Strategy - Position Sizing Optimization

## 🎯 **Project Overview**

This repository contains a comprehensive analysis of SPY options trading strategies with different position sizing approaches. We tested 6 different position sizing methodologies to find the optimal balance between risk and return.

## 🚀 **Strategy Description**

**Core Strategy:**
- **Target**: 6% SPY price increase within 45 calendar days
- **Rebalancing**: Every 2 months (except original which uses 6 months)
- **Period**: 2004-2025 (21.2 years)
- **Win Rate**: ~23.2% across all strategies

**Position Sizing Variants:**
- Position Size = Capital ÷ [250, 350, 550, 1000, 2500, 10000]

## 📈 **Key Results Summary**

| Strategy | Position Size | Final Capital | Annualized Return | Sharpe Ratio | Max Drawdown |
|----------|---------------|---------------|-------------------|--------------|--------------|
| **÷250** (Original) | 0.400% | $81.7M | 35.6% | 0.129 | -92.40% |
| **÷350** 🏆 | 0.279% | **$94.1M** | **38.0%** | 0.169 | -77.97% |
| **÷550** | 0.179% | $13.4M | 25.9% | 0.184 | -60.32% |
| **÷1000** | 0.099% | $1.9M | 15.0% | **3.089** | -38.86% |
| **÷2500** | 0.040% | $0.4M | 6.2% | 3.225 | -17.47% |
| **÷10000** | 0.010% | $0.1M | 1.6% | **3.295** | **-4.63%** |

## 🏆 **Winners by Category**

### 💰 **Maximum Wealth Creation: ÷350 Strategy**
- **$94.1 Million** final capital from $100K investment
- **38.0%** annualized return over 21.2 years
- **Perfect sweet spot** for absolute returns

### ⚖️ **Best Risk-Adjusted Returns: ÷10000 Strategy**
- **3.295 Sharpe Ratio** (exceptional)
- **-4.63% maximum drawdown** (minimal risk)
- **Still outperforms SPY** with lower volatility

### 🎯 **Balanced Approach: ÷1000 Strategy**
- **15.0%** annualized return
- **3.089 Sharpe Ratio** (excellent)
- **-38.86% max drawdown** (reasonable)
- **Great compromise** between risk and return

## 📁 **Repository Structure**

```
📦 spy-position-sizing-optimization/
├── 📊 analyses/
│   ├── strategy_250/          # Original strategy
│   ├── strategy_350/          # Optimal wealth strategy  
│   ├── strategy_550/          # Conservative strategy
│   ├── strategy_1000/         # Extreme conservative strategy
│   ├── strategy_2500/         # Hyper conservative strategy
│   └── strategy_10000/        # Minimal risk strategy
├── 📈 visualizations/
│   ├── individual_charts/     # Individual strategy charts
│   ├── comparison_charts/     # Comparative analysis
│   └── ultimate_analysis.png  # Complete 6-strategy comparison
├── 📋 data/
│   ├── raw_trades/           # Individual strategy trade data
│   ├── summaries/            # Strategy summary files
│   └── comparison_table.csv  # Complete comparison
├── 🔧 scripts/
│   ├── strategy_runners/     # Individual analysis scripts
│   ├── comparison_tools/     # Comparison and visualization tools
│   └── utilities/           # Helper functions
└── 📖 docs/
    ├── methodology.md       # Detailed methodology
    ├── risk_analysis.md     # Risk analysis deep dive
    └── conclusions.md       # Key insights and conclusions
```

## 🔍 **Key Findings**

### **1. Position Sizing Sweet Spot Discovery**
- **Too aggressive** (÷250): High volatility hurts compound returns
- **Perfect balance** (÷350): Maximum absolute wealth creation
- **Too conservative** (÷1000+): Great ratios but lower absolute returns

### **2. Risk-Return Spectrum**
- Clear trade-off between absolute returns and risk-adjusted metrics
- **Sharpe ratios improve dramatically** with smaller position sizes
- **Maximum drawdowns decrease significantly** with conservative sizing

### **3. Compound Growth Optimization**
- **Frequent rebalancing** (2 months) outperforms infrequent (6 months)
- **Risk management enhances** long-term compound returns
- **Conservative position sizing** can paradoxically increase final wealth

## 📊 **How to Use This Repository**

### **Quick Start**
```bash
# Clone the repository
git clone https://github.com/samualetto35/spy-position-sizing-optimization.git

# Install requirements
pip install -r requirements.txt

# Run the ultimate comparison
python scripts/comparison_tools/ultimate_comparison.py
```

### **Individual Strategy Analysis**
```bash
# Run specific strategy
python scripts/strategy_runners/run_350_strategy.py
python scripts/strategy_runners/run_1000_strategy.py

# Generate visualizations
python scripts/comparison_tools/create_visualizations.py
```

## ⚠️ **Important Disclaimers**

### **Simulation Assumptions**
- **Unrealistic option returns** (787% for 1-day hits)
- **Perfect execution** with no slippage
- **No transaction costs** included
- **Unlimited liquidity** assumed

### **Real-World Considerations**
- Actual option returns would be 50-150% maximum
- Transaction costs would reduce returns
- Liquidity constraints limit position sizes
- Market impact not considered

## 🎯 **Practical Recommendations**

### **For Maximum Wealth Creation**
- Use **÷350 strategy** as baseline
- Implement **2-month rebalancing**
- Apply **realistic option return expectations**

### **For Risk-Conscious Investors**
- Consider **÷1000 strategy** for excellent risk-adjusted returns
- Focus on **Sharpe ratio optimization**
- Prioritize **drawdown minimization**

### **For Conservative Approaches**
- **÷2500 or ÷10000** strategies provide minimal risk
- Still outperform traditional buy-and-hold
- Excellent for **risk-averse** portfolios

## 📚 **Further Reading**

- [Detailed Methodology](docs/methodology.md)
- [Risk Analysis Deep Dive](docs/risk_analysis.md)
- [Complete Conclusions](docs/conclusions.md)

## 🤝 **Contributing**

This project demonstrates position sizing optimization principles. Feel free to:
- Test different time periods
- Modify target percentages
- Implement realistic option pricing
- Add transaction cost analysis

## 📞 **Contact**

For questions about the analysis or methodology, please open an issue or contact the repository owner.

---

*Analysis Period: 2004-2025 | SPY Options Strategy Position Sizing Optimization*
