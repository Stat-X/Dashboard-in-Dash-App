from dash import html
from dash import dcc


ue_header = html.Div([
    'Choose an option'
], id='ue_header_of_filter')


ue_options = dcc.RadioItems(
    options=[
        {'label': 'General UE', 'value': 'general_ue'},
        {'label': 'Web Dev', 'value': 'web_dev'},
        {'label': 'Dig Market', 'value': 'dig_market'},
        {'label': 'UX/UI Des', 'value': 'ux_ui_des'},
    ], value='general_ue',
    id='ue_options_radio',
)

ue_container_with_header_and_filter_panel = html.Div([
    ue_header,
    ue_options
], id='ue_container_with_header_and_filter_panel')
