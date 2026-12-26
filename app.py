import streamlit as st
from functions.plot import plot_history

st.set_page_config(page_title='Stock Dashboard')

ticker = st.sidebar.text_input(
    'Ticker:',
    value='AAPL'
).strip().upper()

st.title(f'Stock price from {ticker}')

if ticker:
    fig = plot_history(ticker)
    st.plotly_chart(fig, width='stretch')
else:
    st.info('Digite um ticker na barra lateral (ex: AAPL, TSLA, MSFT, NVDA).')
