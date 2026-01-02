"""
Utility Functions for Time Cycle Analysis
Shared functions used across all analysis pages
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def get_stock_data(stockname, period='max'):
    """
    Fetch stock data from Yahoo Finance

    Args:
        stockname (str): Stock symbol (e.g., 'RELIANCE.NS')
        period (str): Data period - '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max'

    Returns:
        DataFrame: Stock history data
    """
    try:
        stock = yf.Ticker(stockname)
        data = stock.history(period=period, back_adjust=False, auto_adjust=True, prepost=False)
        return data
    except Exception as e:
        raise Exception(f"Failed to fetch data for {stockname}: {str(e)}")


def process_dataframe(df):
    """
    Process and clean stock dataframe

    Args:
        df (DataFrame): Raw stock data from yfinance

    Returns:
        DataFrame: Cleaned and formatted dataframe
    """
    # Ensure index is datetime
    if not pd.api.types.is_datetime64_any_dtype(df.index):
        df.index = pd.to_datetime(df.index)

    # Create Date column from index
    df['Date'] = df.index.strftime('%Y-%m-%d')

    # Round price columns
    df['Open'] = df['Open'].round(2)
    df['High'] = df['High'].round(2)
    df['Low'] = df['Low'].round(2)
    df['Close'] = df['Close'].round(2)

    # Select relevant columns
    df = df[['Date', 'Open', 'High', 'Low', 'Close']]

    return df


def get_unique_years(df):
    """
    Extract unique years from dataframe

    Args:
        df (DataFrame): Stock dataframe with Date column

    Returns:
        list: List of unique years
    """
    df['Date'] = df['Date'].apply(lambda x: datetime.strptime(x, '%Y-%m-%d'))
    df['year'] = df['Date'].apply(lambda x: x.year)
    unique_years = df['year'].unique()
    unique_years_list = unique_years.tolist()
    return unique_years_list


def parse_date(date_str):
    """
    Parse date string to datetime object

    Args:
        date_str (str): Date string in 'YYYY-MM-DD' format

    Returns:
        datetime: Datetime object
    """
    if isinstance(date_str, str):
        return datetime.strptime(date_str, '%Y-%m-%d')
    return date_str


def find_nearest_date(df, target_date, direction='nearest'):
    """
    Find nearest trading date in dataframe

    Args:
        df (DataFrame): Stock dataframe with Date column
        target_date (datetime): Target date to find
        direction (str): 'nearest', 'next', or 'previous'

    Returns:
        datetime: Nearest available trading date
    """
    if direction == 'nearest':
        return min(df['Date'], key=lambda x: abs(x - target_date))
    elif direction == 'next':
        next_date = min(filter(lambda x: x > target_date, df['Date']), default=None)
        return next_date
    elif direction == 'previous':
        prev_date = max(filter(lambda x: x < target_date, df['Date']), default=None)
        return prev_date


def color_direction(val):
    """
    Style function for Direction column (Bullish/Bearish/Flat)

    Args:
        val (str): Direction value

    Returns:
        str: CSS color style
    """
    color = 'green' if val == 'Bullish' else ('red' if val == 'Bearish' else 'black')
    return f'color: {color}'


def calculate_direction(percentage_diff, threshold=0.05):
    """
    Calculate direction based on percentage difference

    Args:
        percentage_diff (float): Percentage difference
        threshold (float): Threshold for bullish (default 0.05%)

    Returns:
        str: 'Bullish', 'Bearish', or 'Flat'
    """
    if percentage_diff >= threshold:
        return 'Bullish'
    elif percentage_diff < 0:
        return 'Bearish'
    else:
        return 'Flat'


def analyze_year_data(stockdf, year, start_date_obj, end_date_obj):
    """
    Analyze stock data for a specific year and date range

    Args:
        stockdf (DataFrame): Processed stock dataframe
        year (int): Year to analyze
        start_date_obj (datetime): Start date
        end_date_obj (datetime): End date

    Returns:
        dict: Analysis result with prices, difference, and direction
    """
    try:
        # Replace year in date objects
        start_date = start_date_obj.replace(year=year)
        end_date = end_date_obj.replace(year=year)

        # Filter dataframe for the current year
        year_stockdf = stockdf[stockdf['Date'].dt.year == year]

        if year_stockdf.empty:
            return None

        # Find nearest trading dates
        start_date = find_nearest_date(year_stockdf, start_date, direction='nearest')
        end_date = find_nearest_date(year_stockdf, end_date, direction='next')

        if start_date is None or end_date is None:
            return None

        # Get prices
        open_price = year_stockdf.loc[year_stockdf['Date'] == start_date, 'Open'].values
        close_price = year_stockdf.loc[year_stockdf['Date'] == end_date, 'Close'].values

        if len(open_price) > 0 and len(close_price) > 0:
            open_price = open_price[0]
            close_price = close_price[0]

            # Calculate difference
            difference = close_price - open_price
            percentage_difference = (difference / open_price) * 100 if open_price != 0 else 0

            return {
                'Year': year,
                'Startdate': start_date.strftime('%Y-%m-%d'),
                'Enddate': end_date.strftime('%Y-%m-%d'),
                'OpenPrice': open_price,
                'ClosePrice': close_price,
                'Difference': difference,
                'Percentage Difference': round(percentage_difference, 2),
                'Direction': calculate_direction(percentage_difference)
            }

        return None

    except Exception as e:
        return None


def calculate_summary_stats(results_df):
    """
    Calculate summary statistics from results

    Args:
        results_df (DataFrame): Results dataframe with Direction column

    Returns:
        dict: Summary statistics
    """
    total_count = len(results_df)

    if total_count == 0:
        return {
            'total': 0,
            'bullish_count': 0,
            'bearish_count': 0,
            'flat_count': 0,
            'bullish_percentage': 0,
            'bearish_percentage': 0
        }

    bullish_count = results_df[results_df['Direction'] == 'Bullish'].shape[0]
    bearish_count = results_df[results_df['Direction'] == 'Bearish'].shape[0]
    flat_count = results_df[results_df['Direction'] == 'Flat'].shape[0]

    # Including flat in both percentages as per original logic
    bullish_percentage = ((bullish_count + flat_count) / total_count) * 100
    bearish_percentage = ((bearish_count + flat_count) / total_count) * 100

    return {
        'total': total_count,
        'bullish_count': bullish_count,
        'bearish_count': bearish_count,
        'flat_count': flat_count,
        'bullish_percentage': round(bullish_percentage, 2),
        'bearish_percentage': round(bearish_percentage, 2)
    }


def format_date_for_display(date_obj, format='%d/%B'):
    """
    Format date for display

    Args:
        date_obj (datetime): Date object
        format (str): Format string

    Returns:
        str: Formatted date string
    """
    return date_obj.strftime(format)


def validate_stock_symbol(symbol):
    """
    Validate if stock symbol exists and can fetch data

    Args:
        symbol (str): Stock symbol

    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period="5d")

        if data.empty:
            return False, f"No data available for {symbol}. Stock may be delisted or invalid."

        return True, ""

    except Exception as e:
        return False, f"Error validating {symbol}: {str(e)}"


def parse_custom_stock_list(input_text):
    """
    Parse custom stock list from user input
    Supports both comma-separated and line-separated input

    Args:
        input_text (str): User input text

    Returns:
        list: List of stock symbols
    """
    if not input_text or not input_text.strip():
        return []

    # Check if comma-separated or line-separated
    if "," in input_text:
        stocks = [s.strip().upper() for s in input_text.split(",") if s.strip()]
    else:
        stocks = [s.strip().upper() for s in input_text.split("\n") if s.strip()]

    return stocks


def get_last_n_years(n=10, exclude_current=False):
    """
    Get list of last N years

    Args:
        n (int): Number of years to get
        exclude_current (bool): Whether to exclude current year

    Returns:
        list: List of years
    """
    current_year = datetime.now().year
    start_year = current_year - n

    if exclude_current:
        years = list(range(current_year - 1, start_year - 1, -1))
    else:
        years = list(range(current_year, start_year - 1, -1))

    return years


def export_to_csv(df, filename_prefix="analysis"):
    """
    Prepare dataframe for CSV export with timestamp

    Args:
        df (DataFrame): Dataframe to export
        filename_prefix (str): Prefix for filename

    Returns:
        tuple: (csv_data, filename)
    """
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{filename_prefix}_{timestamp}.csv"
    csv_data = df.to_csv(index=False)

    return csv_data, filename
