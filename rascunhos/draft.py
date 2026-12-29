
from functions.data import download_data
import plotly.graph_objects as go 

df = download_data('NVDA')

df['ME9'] = df['Close'].rolling(9).mean()
df['ME72'] = df['Close'].rolling(72).mean()

fig = go.Figure()
