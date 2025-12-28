import pandas as pd
from dash import  dcc, html

from PY_modules.import_Data_Sets import deals
#
# slas = deals['STATUS_SLA'].unique()
#
# options = list()
#
#
# for sla in slas:
#     if pd.notna(sla) and sla != 'nan':
#         options.append({'label': sla, 'value': sla})
#
# options.append({'label': 'All', 'value': 'all'})


sla_dropdown = html.Div([
    html.Label(
        "SLA:",
        style={
            'fontWeight': 'bold',
            'fontSize': '16px',
            'color': '#63707D',
            'marginBottom': '4px'
        }
    ),
    dcc.Dropdown(
        id='sla_dropdown',
        options=[],
        value=['all'],
        clearable=False,
        multi=True,
        style={'width': '400px'}
    )
])
