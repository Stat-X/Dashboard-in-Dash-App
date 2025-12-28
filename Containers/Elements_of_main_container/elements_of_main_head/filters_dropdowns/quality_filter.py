from dash import  dcc, html


quality_dropdown = html.Div([
    html.Label("Qualität von Leads:", style={
        'fontWeight': 'bold',
        'fontSize': '16px',
        'color': '#63707D',
        'marginBottom': '10px'
    }),
    dcc.Dropdown(
        id='quality_dropdown',
        options=[],
        value=['all'],
        clearable=False,
        multi=True,
        style={'width': '400px'}
    )
])