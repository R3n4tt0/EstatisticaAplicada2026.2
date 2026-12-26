import plotly.express as px
from plotly.graph_objects import Figure
from functions.data import download_data


def plot_history(ticker: str) -> Figure:
    """Plot historical closing prices for a given stock ticker.

    Parameters
    ----------
    ticker : str
        Stock ticker symbol.

    Returns
    -------
    Figure
        A Plotly line chart showing 'Close' price over 'Date'.
    """
    df = download_data(ticker)

    fig = px.line(
        df,
        x='Date',
        y='Close',
        title=f'{ticker} Stock Price'
    )

    return fig

