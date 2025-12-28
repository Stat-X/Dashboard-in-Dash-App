from dash import html


price_number = html.H4('0',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#2C3E50',
                                'font-size': '26px'
                            },
                            id='price_number')

price_header = html.H5('Lead Preis',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#63707D',
                                'font-size': '20px',
                                'font-weight': 'normal'
                            },
                            id='price_header')

price_content = html.Div([
    price_number,
    price_header
],
style={
    'display': 'flex',
    'flex-direction': 'column',
    'justify-content': 'center',
    'align-items': 'flex-start',
    'padding-left': '10px',
    'height': '100%',
    'width': 'calc(100%-20px)',
},
    id='price_content_card')