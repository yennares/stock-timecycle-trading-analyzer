import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path to import utils and stock_config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import utils
import stock_config

# Page configuration
st.set_page_config(page_icon="💬", layout="wide", page_title="Multi-Stock Analysis")

# Sidebar Information
st.sidebar.markdown("""
# Time Cycle Analysis

## Overview

Welcome to the Time Cycle Analysis tool! This application helps you analyze stock cycles over historical data to identify potential upcycles and downcycles.

### Options

1. **Single Stock Analysis**: This option allows you to analyze a specific stock over a given period.

2. **Multi-Stock Analysis**: With this option, you can analyze a list of stocks over a specified duration from the starting date selected.

3. **Annual Cycle Analysis for Single Stock**: This option examines all dates within a year for a specific stock and duration.

---

Use the options above to navigate through the analysis tools and gain insights into stock performance cycles.

""")

# Display logo
try:
    st.sidebar.image("logo.png", width=300)
except:
    pass

# Main page title
st.subheader("Multi-Stock Time Cycle Analysis", anchor=False, divider="rainbow")

# Default values
DEFAULT_START_DATE = datetime.today().date().strftime('%Y-%m-%d')
TIME_DURATIONS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 21, 22, 28, 29, 30]

# Stock list selection
st.markdown("### 📋 Select Stocks")
col1, col2 = st.columns([1, 1])

with col1:
    stock_list_option = st.selectbox(
        "Choose Stock List:",
        options=stock_config.get_available_lists(),
        index=0,
        help="Select a predefined stock list or choose 'Custom' to enter your own"
    )

# Get stocks based on selection
if stock_list_option == "Custom":
    with col2:
        st.info("👇 Enter your custom stock list below")

    custom_stocks_input = st.text_area(
        "Enter Stock Symbols (one per line or comma-separated):",
        value="RELIANCE.NS,TCS.NS,INFY.NS,HDFCBANK.NS,ICICIBANK.NS",
        height=150,
        help="Enter stock symbols separated by commas or new lines"
    )
    stocks = utils.parse_custom_stock_list(custom_stocks_input)
else:
    stocks = stock_config.get_stock_list(stock_list_option)
    with col2:
        st.success(f"✅ {len(stocks)} stocks selected from {stock_list_option}")

# Date and duration selection
st.markdown("### 📅 Select Date Range")
col3, col4 = st.columns(2)

with col3:
    selected_startdate = st.date_input(
        "Start Date:",
        value=utils.parse_date(DEFAULT_START_DATE),
        format="YYYY-MM-DD",
        help="Select the start date for analysis"
    )

with col4:
    selected_duration = st.selectbox(
        "Duration (days):",
        options=TIME_DURATIONS,
        index=1,
        help="Number of days from start date"
    )

# Analysis button
st.markdown("---")
col_button = st.columns([3, 1, 3])
with col_button[1]:
    analyze_button = st.button("🔍 Analyze Stocks", type="primary", use_container_width=True)

# Main analysis logic
if analyze_button:
    if not stocks or len(stocks) == 0:
        st.error("❌ Please select a stock list or enter custom stocks")
    else:
        # Calculate end date
        startdate = str(selected_startdate)
        start_date_obj = utils.parse_date(startdate)
        end_date_obj = start_date_obj + timedelta(days=selected_duration)
        enddate = end_date_obj.strftime('%Y-%m-%d')

        # Progress tracking
        st.info(f"📊 Analyzing {len(stocks)} stocks from {utils.format_date_for_display(start_date_obj)} for {selected_duration} days...")

        progress_bar = st.progress(0)
        status_text = st.empty()

        bullish_results = []
        bearish_results = []
        total_stocks = len(stocks)
        errors = []

        # Analyze each stock
        for idx, stockname in enumerate(stocks):
            progress = (idx + 1) / total_stocks
            progress_bar.progress(progress)
            status_text.text(f"Analyzing {stockname}... ({idx + 1}/{total_stocks})")

            try:
                # Fetch stock data
                stockdata = utils.get_stock_data(stockname, period='10y')

                if stockdata.empty:
                    errors.append({"Stock": stockname, "Error": "No data available"})
                    continue

                # Process dataframe
                stockdf = utils.process_dataframe(stockdata)
                years = utils.get_unique_years(stockdf)

                results = []

                # Analyze each year
                for year in years:
                    result = utils.analyze_year_data(stockdf, year, start_date_obj, end_date_obj)
                    if result:
                        results.append(result)

                # Calculate statistics
                if results:
                    results_df = pd.DataFrame(results)
                    stats = utils.calculate_summary_stats(results_df)

                    total_count = stats['total']

                    if total_count >= 8:
                        bullish_percentage = stats['bullish_percentage']
                        bearish_percentage = stats['bearish_percentage']

                        # Check if meets 80% threshold
                        if bullish_percentage >= 80:
                            bullish_results.append({
                                'Stock': stockname,
                                'Bullish %': f"{bullish_percentage:.1f}%",
                                'Bullish Years': stats['bullish_count'],
                                'Total Years': total_count,
                                'Start Date': utils.format_date_for_display(start_date_obj),
                                'Duration': f"{selected_duration} days"
                            })
                        elif bearish_percentage >= 80:
                            bearish_results.append({
                                'Stock': stockname,
                                'Bearish %': f"{bearish_percentage:.1f}%",
                                'Bearish Years': stats['bearish_count'],
                                'Total Years': total_count,
                                'Start Date': utils.format_date_for_display(start_date_obj),
                                'Duration': f"{selected_duration} days"
                            })

            except Exception as e:
                errors.append({"Stock": stockname, "Error": str(e)[:100]})

        # Clear progress indicators
        progress_bar.empty()
        status_text.empty()

        # Display summary
        st.markdown("---")
        st.markdown("### 📊 Analysis Summary")

        col_sum1, col_sum2, col_sum3 = st.columns(3)

        with col_sum1:
            st.metric("Total Stocks Analyzed", total_stocks)

        with col_sum2:
            st.metric("Bullish Stocks (≥80%)", len(bullish_results))

        with col_sum3:
            st.metric("Bearish Stocks (≥80%)", len(bearish_results))

        # Display bullish results
        if bullish_results:
            st.markdown("---")
            st.markdown("### ✅ Bullish Stocks (≥80% Success Rate)")
            st.markdown(
                f"<div style='padding: 10px; background-color: #d4edda; border-left: 5px solid #28a745; border-radius: 5px; margin-bottom: 15px;'>"
                f"<p style='color: #155724; margin: 0;'><b>{len(bullish_results)} stocks</b> show bullish patterns "
                f"from <b>{utils.format_date_for_display(start_date_obj)}</b> for <b>{selected_duration} days</b> "
                f"with at least 80% positive outcomes over the last 10 years.</p>"
                f"</div>",
                unsafe_allow_html=True
            )

            bullish_df = pd.DataFrame(bullish_results)
            st.dataframe(bullish_df, use_container_width=True, height=min(400, len(bullish_results) * 35 + 38))

            # Export bullish results
            csv_data, filename = utils.export_to_csv(bullish_df, f"bullish_stocks_analysis")
            st.download_button(
                label="📥 Download Bullish Stocks as CSV",
                data=csv_data,
                file_name=filename,
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info(f"ℹ️ No stocks found with ≥80% bullish pattern from {utils.format_date_for_display(start_date_obj)} for {selected_duration} days.")

        # Display bearish results
        if bearish_results:
            st.markdown("---")
            st.markdown("### ⚠️ Bearish Stocks (≥80% Success Rate)")
            st.markdown(
                f"<div style='padding: 10px; background-color: #f8d7da; border-left: 5px solid #dc3545; border-radius: 5px; margin-bottom: 15px;'>"
                f"<p style='color: #721c24; margin: 0;'><b>{len(bearish_results)} stocks</b> show bearish patterns "
                f"from <b>{utils.format_date_for_display(start_date_obj)}</b> for <b>{selected_duration} days</b> "
                f"with at least 80% negative outcomes over the last 10 years.</p>"
                f"</div>",
                unsafe_allow_html=True
            )

            bearish_df = pd.DataFrame(bearish_results)
            st.dataframe(bearish_df, use_container_width=True, height=min(400, len(bearish_results) * 35 + 38))

            # Export bearish results
            csv_data, filename = utils.export_to_csv(bearish_df, f"bearish_stocks_analysis")
            st.download_button(
                label="📥 Download Bearish Stocks as CSV",
                data=csv_data,
                file_name=filename,
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info(f"ℹ️ No stocks found with ≥80% bearish pattern from {utils.format_date_for_display(start_date_obj)} for {selected_duration} days.")

        # Display errors if any
        if errors:
            st.markdown("---")
            st.warning(f"⚠️ {len(errors)} stocks failed to analyze")
            with st.expander("View Error Details"):
                error_df = pd.DataFrame(errors)
                st.dataframe(error_df, use_container_width=True)

        # Final message
        if not bullish_results and not bearish_results and not errors:
            st.info("ℹ️ Analysis complete. No stocks met the ≥80% threshold for bullish or bearish patterns.")

# Instructions when page loads
if not analyze_button:
    st.markdown("""
    ---
    ### 📖 How to Use

    1. **Select Stock List**: Choose from predefined lists (Sample 5, Nifty 50, Nifty 500, etc.) or select 'Custom'
    2. **Custom Stocks** (Optional): If you selected 'Custom', enter stock symbols (one per line or comma-separated)
    3. **Select Start Date**: Choose the start date for analysis
    4. **Select Duration**: Pick how many days from the start date to analyze
    5. **Click Analyze**: The tool will scan all selected stocks
    6. **View Results**: Only stocks with ≥80% bullish or bearish patterns will be shown
    7. **Export Data**: Download results as CSV for further analysis

    ### 📊 Understanding Results

    **Bullish Stocks (≥80%)**:
    - Stocks that showed positive returns in at least 80% of years
    - Good candidates for potential long positions during this period

    **Bearish Stocks (≥80%)**:
    - Stocks that showed negative returns in at least 80% of years
    - May indicate seasonal weakness or patterns to avoid

    ### 💡 Tips

    - **Sample 5**: Quick test with 5 stocks (fast)
    - **Nifty 50**: Analyze India's top 50 stocks (moderate speed)
    - **Nifty 500**: Comprehensive analysis of 500 stocks (slower, more thorough)
    - **S&P 500 Top 50**: Analyze US market leaders
    - **Custom**: Analyze your own watchlist

    ### ⚙️ Performance Notes

    - Analyzing 500 stocks can take 5-10 minutes depending on internet speed
    - Each stock requires fetching 10 years of historical data
    - Progress bar shows real-time status
    - Results are filtered to show only high-confidence patterns (≥80%)
    """)

# Styling
st.markdown("""
    <style>
        .reportview-container {
            margin-top: -1em;
        }
        #MainMenu {
            visibility: hidden;
        }
        footer {
            visibility: hidden;
        }
        .stDeployButton {
            display: none;
        }
        #stDecoration {
            display: none;
        }
    </style>
""", unsafe_allow_html=True)
