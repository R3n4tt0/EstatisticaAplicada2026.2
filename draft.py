
import plotly.express as px
from functions.data import dowload_data

df = dowload_data ('BTC-USD')

px.line(
    df, 
    x= 'Date',
    y= 'Close'
)