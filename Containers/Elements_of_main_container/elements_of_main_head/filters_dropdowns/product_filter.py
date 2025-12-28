# import pandas as pd
from dash import  dcc, html

# product_dropdown = dcc.Dropdown(
#     id='product_dropdown',
#     options=[],
#     value=['all'],
#     clearable=False,
#     multi=True
# )

product_dropdown = html.Div([
    html.Label(
        "Kurs:",
        style={
            'fontWeight': 'bold',
            'fontSize': '16px',
            'color': '#63707D',
            'marginBottom': '4px'
        }
    ),
    dcc.Dropdown(
        id='product_dropdown',
        options=[],
        value=['all'],
        clearable=False,
        multi=True,
        style={'width': '400px'}
    )
])