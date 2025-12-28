from dash import html

calls_to_close_number = html.H4(
    '0',
    style={
        'margin': '0',
        'padding': '0',
        'fontSize': '26px',
        'color': '#2C3E50',
    },
    id='calls_to_close_number'

)

calls_to_close_header = html.H5(
    'Anrufe zum Abschl.',
    style={
        'margin': '0',
        'padding': '0',
        'fontSize': '14px',
        'color': '#63707D',
        'font-weight': 'normal'
    },
    id='calls_to_close_header'
)

calls_to_close_content = html.Div([
    calls_to_close_number,
    calls_to_close_header,
],
    style={
        'display': 'flex',
        'flexDirection': 'column',
        'justifyContent': 'center',
        'alignItems': 'flex-start',
        'height': '100%',
        'width': 'calc(100%-20px)',
        'padding-left': '10px'
    },

    id='calls_to_close_content'
)