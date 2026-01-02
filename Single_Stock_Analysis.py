import streamlit as st
import pandas as pd
from datetime import datetime
import utils
import stock_config

# Page configuration
st.set_page_config(page_icon="💬", layout="wide", page_title="Time Cycle Analysis")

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
    st.sidebar.image("logo.png", use_container_width=300)
except:
    pass

# Main page title
st.subheader("Single Stock Time Cycle Analysis", anchor=False, divider="rainbow")

# Default values
DEFAULT_START_DATE = datetime.today().date().strftime('%Y-%m-%d')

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
    selected_stocks = [custom_stock.strip().upper()] if custom_stock.strip() else []
    selected_stock = selected_stocks[0] if selected_stocks else None
else:
    available_stocks = stock_config.get_stock_list(stock_list_option)
    with col2:
        selected_stock = st.selectbox(
            "Select Stock:",
            options=available_stocks,
            index=0,
            help="Select the stock you want to analyze"
        )

# Date range selection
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
    selected_enddate = st.date_input(
        "End Date:",
        value=utils.parse_date(DEFAULT_START_DATE),
        format="YYYY-MM-DD",
        help="Select the end date for analysis"
    )

# Analysis button
st.markdown("---")
col_button = st.columns([3, 1, 3])
with col_button[1]:
    analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)

# Main analysis logic
if analyze_button:
    if not selected_stock:
        st.error("❌ Please select or enter a stock symbol")
    else:
        # Validate dates
        if selected_startdate >= selected_enddate:
            st.error("❌ End date must be after start date")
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
                        years = utils.get_unique_years(stockdf)

                        # Progress bar for analyzing years
                        progress_bar = st.progress(0)
                        status_text = st.empty()

                        results = []
                        start_date_obj = utils.parse_date(str(selected_startdate))
                        end_date_obj = utils.parse_date(str(selected_enddate))

                        # Analyze each year
                        for idx, year in enumerate(years):
                            progress = (idx + 1) / len(years)
                            progress_bar.progress(progress)
                            status_text.text(f"Analyzing year {year}... ({idx + 1}/{len(years)})")

                            result = utils.analyze_year_data(stockdf, year, start_date_obj, end_date_obj)

                            if result:
                                results.append(result)

                        # Clear progress indicators
                        progress_bar.empty()
                        status_text.empty()

                        # Create results dataframe
                        if results:
                            results_df = pd.DataFrame(results)
                            stats = utils.calculate_summary_stats(results_df)

                            # Display summary card
                            if stats['total'] >= 2:
                                st.markdown("### 📊 Analysis Summary")

                                col_sum1, col_sum2, col_sum3, col_sum4 = st.columns(4)

                                with col_sum1:
                                    st.metric("Total Years", stats['total'])

                                with col_sum2:
                                    st.metric("Bullish", f"{stats['bullish_count']} ({stats['bullish_percentage']:.1f}%)")

                                with col_sum3:
                                    st.metric("Bearish", f"{stats['bearish_count']} ({stats['bearish_percentage']:.1f}%)")

                                with col_sum4:
                                    st.metric("Flat", stats['flat_count'])

                                # Display verdict
                                st.markdown("---")
                                if stats['bullish_percentage'] >= 50:
                                    st.markdown(
                                        f"<div style='padding: 15px; background-color: #d4edda; border-left: 5px solid #28a745; border-radius: 5px;'>"
                                        f"<h4 style='color: #155724; margin: 0;'>✅ Bullish Pattern Detected</h4>"
                                        f"<p style='color: #155724; margin: 5px 0 0 0;'><b>{selected_stock}</b> from "
                                        f"<b>{utils.format_date_for_display(start_date_obj)}</b> to "
                                        f"<b>{utils.format_date_for_display(end_date_obj)}</b> shows a bullish trend "
                                        f"with <b>{stats['bullish_percentage']:.1f}%</b> positive outcomes over the last {stats['total']} years.</p>"
                                        f"</div>",
                                        unsafe_allow_html=True
                                    )
                                elif stats['bearish_percentage'] >= 50:
                                    st.markdown(
                                        f"<div style='padding: 15px; background-color: #f8d7da; border-left: 5px solid #dc3545; border-radius: 5px;'>"
                                        f"<h4 style='color: #721c24; margin: 0;'>⚠️ Bearish Pattern Detected</h4>"
                                        f"<p style='color: #721c24; margin: 5px 0 0 0;'><b>{selected_stock}</b> from "
                                        f"<b>{utils.format_date_for_display(start_date_obj)}</b> to "
                                        f"<b>{utils.format_date_for_display(end_date_obj)}</b> shows a bearish trend "
                                        f"with <b>{stats['bearish_percentage']:.1f}%</b> negative outcomes over the last {stats['total']} years.</p>"
                                        f"</div>",
                                        unsafe_allow_html=True
                                    )
                                else:
                                    st.info("ℹ️ No clear pattern detected. Results are mixed.")

                                # Display detailed results
                                st.markdown("### 📈 Detailed Year-by-Year Analysis")
                                styled_df = results_df.style.applymap(utils.color_direction, subset=['Direction'])
                                st.dataframe(styled_df, use_container_width=True, height=min(600, len(results_df) * 35 + 38))

                                # Export button
                                csv_data, filename = utils.export_to_csv(results_df, f"single_stock_analysis_{selected_stock}")
                                st.download_button(
                                    label="📥 Download Results as CSV",
                                    data=csv_data,
                                    file_name=filename,
                                    mime="text/csv",
                                    use_container_width=True
                                )
                            else:
                                st.warning(f"⚠️ Not enough data points. Only {stats['total']} year(s) of data available. Need at least 2 years for meaningful analysis.")

                        else:
                            st.error("❌ No valid data found for the selected date range across available years.")

                except Exception as e:
                    st.error(f"❌ Error analyzing {selected_stock}: {str(e)}")

# Instructions when page loads
if not analyze_button:
    st.markdown("""
    ---
    ### 📖 How to Use

    1. **Select Stock List**: Choose from predefined lists (Sample 5, Nifty 50, etc.) or select 'Custom' to enter your own stock symbol
    2. **Choose Stock**: Pick a specific stock from the dropdown (or enter custom symbol)
    3. **Select Date Range**: Choose start and end dates for your analysis period
    4. **Click Analyze**: The tool will analyze this date range across the last 10 years
    5. **View Results**: See summary statistics and detailed year-by-year breakdown
    6. **Export Data**: Download results as CSV for further analysis

    ### 📊 Understanding Results

    - **Bullish**: Stock price increased during the selected period
    - **Bearish**: Stock price decreased during the selected period
    - **Flat**: Stock price remained relatively stable (change < 0.05%)

    The analysis shows you whether the selected date range has historically been bullish or bearish for the chosen stock,
    helping you identify seasonal patterns and time cycles.

    ### 💡 Tips

    - Use **Sample 5** for quick testing
    - Use **Nifty 50/100/200/500** for Indian stocks
    - Use **S&P 500 Top 50** for US stocks
    - Use **Custom** for any specific stock symbol
    - Ensure you have at least 2 years of historical data for meaningful analysis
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
