from dash import dcc, html

#this is a switcher between the  charts-panel and unit-economy panel
charts_or_ue = dcc.RadioItems(
    options=[
        {'label': 'Diagramme', 'value': 'charts'},
        {'label': 'Unit Ökonomie', 'value': 'ue'},
    ],
    value='charts', id='charts_or_ue',
)

container_of_switcher = html.Div([charts_or_ue], id='container_of_switcher')