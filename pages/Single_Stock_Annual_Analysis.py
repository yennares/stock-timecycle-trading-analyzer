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
st.set_page_config(page_icon="💬", layout="wide", page_title="Annual Cycle Analysis")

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
st.subheader("Single Stock Annual Time Cycle Analysis", anchor=False, divider="rainbow")

# Stock list selection
st.markdown("### 📋 Select Stock")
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
        custom_stock = st.text_input(
            "Enter Stock Symbol:",
            value="RELIANCE.NS",
            help="Enter a single stock symbol (e.g., RELIANCE.NS for NSE, AAPL for US stocks)"
        )
    selected_stock = custom_stock.strip().upper() if custom_stock.strip() else None
else:
    available_stocks = stock_config.get_stock_list(stock_list_option)
    with col2:
        selected_stock = st.selectbox(
            "Select Stock:",
            options=available_stocks,
            index=0,
            help="Select the stock you want to analyze"
        )

# Info about the analysis
st.markdown("### ℹ️ Analysis Configuration")
st.info("""
This analysis will:
- Scan **all 365 days** of the year (Jan 1 to Dec 31)
- Test **3, 4, and 5 day** durations for each date
- Analyze the **last 5 years** of historical data
- Show only patterns with **≥80% bullish or bearish** success rate

**Total calculations**: 365 dates × 3 durations × 5 years = **~5,475 data points**
""")

# Analysis button
st.markdown("---")
col_button = st.columns([3, 1, 3])
with col_button[1]:
    analyze_button = st.button("🔍 Start Analysis", type="primary", use_container_width=True)

# Main analysis logic
if analyze_button:
    if not selected_stock:
        st.error("❌ Please select or enter a stock symbol")
    else:
        # Progress indicator
        with st.spinner(f"Fetching data for {selected_stock}..."):
            try:
                # Fetch stock data
                stockdata = utils.get_stock_data(selected_stock, period='max')

                if stockdata.empty:
                    st.error(f"❌ No data available for {selected_stock}. Stock may be delisted or invalid.")
                else:
                    # Process dataframe
                    stockdf = utils.process_dataframe(stockdata)
                    all_years = utils.get_unique_years(stockdf)

                    # Get last 5 years (excluding current year if needed)
                    current_year = datetime.now().year
                    years = [y for y in all_years if y < current_year][-5:]  # Last 5 complete years

                    if len(years) < 5:
                        st.warning(f"⚠️ Only {len(years)} years of data available. Need at least 5 years for this analysis.")
                        years = all_years[-5:] if len(all_years) >= 5 else all_years

                    st.success(f"✅ Analyzing years: {', '.join(map(str, years))}")

                    # Progress tracking
                    st.info("🔄 Starting comprehensive annual analysis...")

                    progress_bar = st.progress(0)
                    status_text = st.empty()

                    bullish_patterns = []
                    bearish_patterns = []

                    # Reference year for dates (use 2024)
                    reference_year = 2024
                    date_range = pd.date_range(start=f'{reference_year}-01-01', end=f'{reference_year}-12-31')

                    # Durations to test
                    durations = [3, 4, 5]

                    total_combinations = len(date_range) * len(durations)
                    current_combination = 0

                    # Analyze each date
                    for date in date_range:
                        for duration in durations:
                            current_combination += 1
                            progress = current_combination / total_combinations
                            progress_bar.progress(progress)
                            status_text.text(
                                f"Analyzing {date.strftime('%B %d')} with {duration} day duration... "
                                f"({current_combination}/{total_combinations})"
                            )

                            startdate = date.strftime('%Y-%m-%d')
                            start_date_obj = datetime.strptime(startdate, '%Y-%m-%d')
                            end_date_obj = start_date_obj + timedelta(days=duration)

                            results = []

                            # Analyze each year
                            for year in years:
                                try:
                                    result = utils.analyze_year_data(stockdf, year, start_date_obj, end_date_obj)
                                    if result:
                                        results.append(result)
                                except:
                                    pass

                            # Calculate statistics
                            if results and len(results) >= 4:  # Need at least 4 out of 5 years
                                results_df = pd.DataFrame(results)
                                stats = utils.calculate_summary_stats(results_df)

                                total_count = stats['total']
                                bullish_percentage = stats['bullish_percentage']
                                bearish_percentage = stats['bearish_percentage']

                                # Check if meets 80% threshold
                                if bullish_percentage >= 80:
                                    bullish_patterns.append({
                                        'Start Date': date.strftime('%b %d'),
                                        'Duration': f"{duration} days",
                                        'End Date': (date + timedelta(days=duration)).strftime('%b %d'),
                                        'Bullish %': f"{bullish_percentage:.1f}%",
                                        'Bullish Years': f"{stats['bullish_count']}/{total_count}",
                                        'Years Analyzed': ', '.join(map(str, years))
                                    })
                                elif bearish_percentage >= 80:
                                    bearish_patterns.append({
                                        'Start Date': date.strftime('%b %d'),
                                        'Duration': f"{duration} days",
                                        'End Date': (date + timedelta(days=duration)).strftime('%b %d'),
                                        'Bearish %': f"{bearish_percentage:.1f}%",
                                        'Bearish Years': f"{stats['bearish_count']}/{total_count}",
                                        'Years Analyzed': ', '.join(map(str, years))
                                    })

                    # Clear progress indicators
                    progress_bar.empty()
                    status_text.empty()

                    # Display summary
                    st.markdown("---")
                    st.markdown("### 📊 Analysis Summary")

                    col_sum1, col_sum2, col_sum3 = st.columns(3)

                    with col_sum1:
                        st.metric("Combinations Tested", f"{total_combinations:,}")

                    with col_sum2:
                        st.metric("Bullish Patterns Found", len(bullish_patterns))

                    with col_sum3:
                        st.metric("Bearish Patterns Found", len(bearish_patterns))

                    # Display bullish patterns
                    if bullish_patterns:
                        st.markdown("---")
                        st.markdown("### ✅ Bullish Patterns (≥80% Success Rate)")
                        st.markdown(
                            f"<div style='padding: 10px; background-color: #d4edda; border-left: 5px solid #28a745; border-radius: 5px; margin-bottom: 15px;'>"
                            f"<p style='color: #155724; margin: 0;'>Found <b>{len(bullish_patterns)} time periods</b> where "
                            f"<b>{selected_stock}</b> showed consistent bullish behavior with ≥80% success rate over the last 5 years.</p>"
                            f"</div>",
                            unsafe_allow_html=True
                        )

                        bullish_df = pd.DataFrame(bullish_patterns)
                        st.dataframe(bullish_df, use_container_width=True, height=min(500, len(bullish_patterns) * 35 + 38))

                        # Export bullish patterns
                        csv_data, filename = utils.export_to_csv(bullish_df, f"annual_bullish_patterns_{selected_stock}")
                        st.download_button(
                            label="📥 Download Bullish Patterns as CSV",
                            data=csv_data,
                            file_name=filename,
                            mime="text/csv",
                            use_container_width=True
                        )
                    else:
                        st.info(f"ℹ️ No bullish patterns found with ≥80% success rate for {selected_stock}")

                    # Display bearish patterns
                    if bearish_patterns:
                        st.markdown("---")
                        st.markdown("### ⚠️ Bearish Patterns (≥80% Success Rate)")
                        st.markdown(
                            f"<div style='padding: 10px; background-color: #f8d7da; border-left: 5px solid #dc3545; border-radius: 5px; margin-bottom: 15px;'>"
                            f"<p style='color: #721c24; margin: 0;'>Found <b>{len(bearish_patterns)} time periods</b> where "
                            f"<b>{selected_stock}</b> showed consistent bearish behavior with ≥80% success rate over the last 5 years.</p>"
                            f"</div>",
                            unsafe_allow_html=True
                        )

                        bearish_df = pd.DataFrame(bearish_patterns)
                        st.dataframe(bearish_df, use_container_width=True, height=min(500, len(bearish_patterns) * 35 + 38))

                        # Export bearish patterns
                        csv_data, filename = utils.export_to_csv(bearish_df, f"annual_bearish_patterns_{selected_stock}")
                        st.download_button(
                            label="📥 Download Bearish Patterns as CSV",
                            data=csv_data,
                            file_name=filename,
                            mime="text/csv",
                            use_container_width=True
                        )
                    else:
                        st.info(f"ℹ️ No bearish patterns found with ≥80% success rate for {selected_stock}")

                    # Final message
                    if bullish_patterns or bearish_patterns:
                        st.success("✅ Analysis completed successfully!")
                    else:
                        st.warning(f"⚠️ No strong patterns (≥80%) found for {selected_stock}. Try a different stock or adjust criteria.")

            except Exception as e:
                st.error(f"❌ Error analyzing {selected_stock}: {str(e)}")

# Instructions when page loads
if not analyze_button:
    st.markdown("""
    ---
    ### 📖 How to Use

    1. **Select Stock List**: Choose from predefined lists or select 'Custom'
    2. **Choose Stock**: Pick a specific stock to analyze
    3. **Click Start Analysis**: The tool will comprehensively analyze all possible date/duration combinations
    4. **Wait for Results**: This analysis takes time as it processes thousands of combinations
    5. **Review Patterns**: See which dates and durations showed consistent bullish or bearish patterns
    6. **Export Data**: Download results as CSV for further analysis

    ### 📊 Understanding Results

    **Bullish Patterns**:
    - Date ranges that consistently produced positive returns (≥80% of years)
    - Example: "Jan 15 for 5 days" showed gains in 4 out of 5 years

    **Bearish Patterns**:
    - Date ranges that consistently produced negative returns (≥80% of years)
    - Example: "Mar 20 for 3 days" showed losses in 4 out of 5 years

    ### 💡 Use Cases

    - **Entry Timing**: Identify historically favorable entry dates
    - **Exit Timing**: Know when to avoid or exit positions
    - **Seasonal Patterns**: Discover recurring seasonal trends
    - **Risk Management**: Avoid periods with consistent negative performance

    ### ⚙️ Performance Notes

    - **Analysis Time**: 2-5 minutes per stock depending on data availability
    - **Calculations**: ~5,475 combinations per stock (365 dates × 3 durations × 5 years)
    - **Data Requirements**: Minimum 5 years of historical data
    - **Threshold**: Only patterns with ≥80% success rate are shown

    ### 📅 What Gets Analyzed

    - **All 365 days**: January 1 through December 31
    - **3 durations**: 3-day, 4-day, and 5-day holding periods
    - **5 years**: Historical data from the last 5 complete years
    - **Smart filtering**: Only shows high-confidence patterns (≥80%)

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
