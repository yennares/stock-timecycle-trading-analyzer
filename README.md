# 📈 Time Cycle Strategy Analyzer

A powerful, interactive web application for analyzing stock market time cycles and seasonal patterns. Discover high-confidence trading opportunities by identifying recurring bullish and bearish trends across historical data.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🌟 Features

### 📊 Three Powerful Analysis Modes

#### 1. **Single Stock Analysis**
- Analyze a specific stock over a custom date range
- Compare performance across the last 10 years
- Identify if specific periods are historically bullish or bearish
- Get detailed year-by-year breakdowns with statistics

#### 2. **Multi-Stock Scanner**
- Scan hundreds of stocks simultaneously
- Filter by predefined lists (Nifty 50/100/200/500, S&P 500)
- Find stocks with ≥80% bullish or bearish patterns
- Perfect for discovering seasonal trading opportunities

#### 3. **Annual Pattern Detection**
- Comprehensive analysis of all 365 days in a year
- Tests multiple duration periods (3, 4, 5 days)
- Analyzes last 5 years of historical data
- Identifies the best entry and exit dates for a stock

---

## 🎯 Key Capabilities

✅ **Smart Stock Lists**
- Pre-configured lists: Nifty 50, 100, 200, 500, S&P 500 Top 50
- Custom stock input support
- Easy-to-manage configuration file

✅ **Advanced Analytics**
- Historical pattern recognition
- Statistical confidence metrics
- Bullish/Bearish/Flat classification
- 80% threshold filtering for high-confidence signals

✅ **Professional UI**
- Real-time progress tracking
- Beautiful summary dashboards
- Color-coded results
- Interactive data tables

✅ **Export & Share**
- CSV export with timestamps
- Downloadable analysis results
- Easy data portability

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yennares/stock-timecycle-trading-analyzer.git
cd stock-timecycle-trading-analyzer
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run Single_Stock_Analysis.py
```

4. **Open in browser**
The app will automatically open at `http://localhost:8501`

---

## 📖 Usage Guide

### Single Stock Analysis

1. Select a stock list or enter a custom symbol
2. Choose your start and end dates
3. Click "Analyze" to see historical patterns
4. Review the summary metrics and detailed breakdown
5. Export results as CSV if needed

**Example Use Case:**
> "Is RELIANCE.NS historically bullish from January 15 to February 28?"

### Multi-Stock Scanner

1. Choose a stock list (e.g., Nifty 500)
2. Select a start date and duration
3. Click "Analyze Stocks"
4. See only stocks with ≥80% success rate
5. Export bullish or bearish stocks separately

**Example Use Case:**
> "Which Nifty 50 stocks are bullish in December for 5-day holds?"

### Annual Pattern Detection

1. Select a single stock
2. Click "Start Analysis"
3. Wait for comprehensive scan (2-5 minutes)
4. Review discovered patterns by date and duration
5. Export high-confidence patterns

**Example Use Case:**
> "What are the best trading dates for TCS.NS throughout the year?"

---

## 📁 Project Structure

```
TimeCycleStrategy/
├── Single_Stock_Analysis.py          # Main page - Single stock analysis
├── pages/
│   ├── Multi_Stock_Analysis.py       # Multi-stock scanner
│   └── Single_Stock_Annual_Analysis.py # Annual pattern detection
├── stock_config.py                   # Stock list configuration
├── utils.py                          # Shared utility functions
├── requirements.txt                  # Python dependencies
├── logo.png                          # Application logo
└── README.md                         # This file
```

---

## 🛠️ Configuration

### Adding Custom Stock Lists

Edit `stock_config.py` to add your own stock lists:

```python
# Add your custom list
MY_WATCHLIST = [
    "STOCK1.NS",
    "STOCK2.NS",
    "STOCK3.NS"
]

# Add to STOCK_LISTS dictionary
STOCK_LISTS = {
    "Sample 5": SAMPLE_5,
    "Nifty 50": NIFTY_50,
    "My Watchlist": MY_WATCHLIST,  # Your custom list
    "Custom": []
}
```

### Stock Symbol Format

- **Indian Stocks (NSE)**: Add `.NS` suffix (e.g., `RELIANCE.NS`)
- **Indian Stocks (BSE)**: Add `.BO` suffix (e.g., `RELIANCE.BO`)
- **US Stocks**: Use ticker symbol directly (e.g., `AAPL`, `TSLA`)
- **Other Markets**: Check [Yahoo Finance](https://finance.yahoo.com) for correct suffix

---

## 📊 Understanding the Results

### Direction Classification

- **Bullish** 🟢: Stock price increased ≥0.05% during the period
- **Bearish** 🔴: Stock price decreased during the period
- **Flat** ⚫: Stock price changed <0.05% (minimal movement)

### Success Rate Threshold

Results are filtered to show only patterns with **≥80% success rate**, meaning:
- For a 10-year analysis: Pattern occurred in at least 8 out of 10 years
- For a 5-year analysis: Pattern occurred in at least 4 out of 5 years

This ensures high-confidence signals and reduces noise.

---

## 🔧 Technical Details

### Built With

- **[Streamlit](https://streamlit.io)** - Web application framework
- **[yfinance](https://github.com/ranaroussi/yfinance)** - Yahoo Finance API wrapper
- **[Pandas](https://pandas.pydata.org)** - Data manipulation and analysis
- **[NumPy](https://numpy.org)** - Numerical computing

### Data Source

- Historical stock data fetched from Yahoo Finance
- Supports global markets (US, India, EU, Asia, etc.)
- Real-time data retrieval (no cached/outdated data)

### Performance

- **Single Stock**: ~1-2 seconds per analysis
- **Multi-Stock (500 stocks)**: ~5-10 minutes depending on internet speed
- **Annual Analysis**: ~2-5 minutes per stock (~5,475 calculations)

---

## 🎓 Use Cases

### For Day Traders
- Identify intraday patterns and short-term cycles
- Find optimal entry/exit dates based on historical data

### For Swing Traders
- Discover multi-day patterns (3-5 day holds)
- Plan trades around seasonal trends

### For Investors
- Understand long-term seasonal patterns
- Optimize accumulation and distribution timing

### For Researchers
- Study market seasonality and time cycles
- Export data for further statistical analysis

---

## ⚠️ Important Notes

### Disclaimer

This tool is for **educational and research purposes only**. Past performance does not guarantee future results. Always conduct your own research and consult with financial advisors before making investment decisions.

### Data Limitations

- Historical patterns may not repeat in the future
- External factors (news, events, policy changes) can override seasonal patterns
- Results are based on historical data only and don't account for fundamental changes

### Best Practices

1. **Combine with other analysis**: Use time cycle analysis alongside technical and fundamental analysis
2. **Risk management**: Always use stop-losses and position sizing
3. **Regular updates**: Stock lists may need updating as companies get delisted/listed
4. **Internet connection**: Required for fetching real-time data from Yahoo Finance

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository from [yennares/stock-timecycle-trading-analyzer](https://github.com/yennares/stock-timecycle-trading-analyzer)
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contribution

- Add more stock lists (sector-based, market-cap based)
- Implement additional technical indicators
- Add data visualization (charts, graphs)
- Improve performance optimization
- Add unit tests
- Enhance documentation

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Yahoo Finance](https://finance.yahoo.com) for providing free historical stock data
- [Streamlit](https://streamlit.io) for the amazing web framework
- The open-source community for inspiration and tools

---

## 📧 Contact & Support

- **GitHub Issues**: [Report bugs or request features](https://github.com/yennares/stock-timecycle-trading-analyzer/issues)
- **Discussions**: [Ask questions or share ideas](https://github.com/yennares/stock-timecycle-trading-analyzer/discussions)

---

## 🔮 Roadmap

### Planned Features

- [ ] Add visualization charts (candlestick, line charts)
- [ ] Implement backtesting functionality
- [ ] Add more technical indicators (RSI, MACD, Moving Averages)
- [ ] Create mobile-responsive design
- [ ] Add user authentication and saved preferences
- [ ] Implement real-time alerts for pattern detection
- [ ] Add support for cryptocurrencies
- [ ] Create API endpoints for programmatic access

---

## 📸 Screenshots

<!-- Add screenshots here after deploying -->

### Single Stock Analysis
![Single Stock Analysis](screenshots/single_stock.png)

### Multi-Stock Scanner
![Multi-Stock Scanner](screenshots/multi_stock.png)

### Annual Pattern Detection
![Annual Patterns](screenshots/annual_analysis.png)

---

## ⭐ Star History

If you find this project useful, please consider giving it a star! It helps others discover the tool.

---

**Built with ❤️ for traders and investors worldwide**

---

**Repository**: [https://github.com/yennares/stock-timecycle-trading-analyzer](https://github.com/yennares/stock-timecycle-trading-analyzer)
