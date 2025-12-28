from dash import html


profit_number = html.H4('0',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#2C3E50',
                                'font-size': '26px'
                            },
                            id='profit_number')

profit_header = html.H5('Gewinn',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#63707D',
                                'font-size': '20px',
                                'font-weight': 'normal'
                            },
                            id='profit_header')

profit_content = html.Div([
    profit_number,
    profit_header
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
    id='profit_content_card')