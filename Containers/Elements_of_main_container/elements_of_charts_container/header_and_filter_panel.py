from dash import html
from dash import dcc

#everything here is for charts-panel

header = html.Div([
    'Choose a chart'
], id='header_of_filter_of_charts')


charts_options = dcc.RadioItems(
    options=[
        {'label': 'Funnel', 'value': 'funnel'},
        {'label': 'Manager efficiency', 'value': 'manager_efficiency'},
        {'label': 'Source AVG price', 'value': 'source_AVG_analys'},
        {'label': 'Source SUM price', 'value': 'source_SUM_analys'},
        {'label': 'Source Conversion', 'value': 'source_conversion_analys'},
        {'label': 'Payment methods', 'value': 'payment_methods'},
    ], value='funnel',
    id='chart_options',
)

container_with_header_and_filter_panel = html.Div([
    header,
    charts_options
], id='container_with_header_and_filter_panel')


