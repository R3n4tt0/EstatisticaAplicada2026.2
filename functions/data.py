import pandas as pd
import yfinance as yf


def download_data(ticker: str = 'AAPL') -> pd.DataFrame:
    """Download historical market data for a given ticker from Yahoo Finance.

    Parameters
    ----------
    ticker : str, optional
        Stock ticker symbol to download data for (default is 'AAPL').

    Returns
    -------
    pd.DataFrame
        DataFrame containing historical market data (Date, Open, High, Low,
        Close, Volume, etc.) for the last 1 year, with the index reset so
        that 'Date' is a column.
    """
    df = yf.download(
        tickers=ticker,
        multi_level_index=False,
        period='1y'
    ).reset_index()

    return df

