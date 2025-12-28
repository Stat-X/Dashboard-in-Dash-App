from dash import html


trades_number = html.H4('0',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#2C3E50',
                                'font-size': '26px'
                            },
                            id='trades_number')

trades_header = html.H5('Geschäfte',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#63707D',
                                'font-size': '20px',
                                'font-weight': 'normal'
                            },
                            id='trades_header')

trade_content = html.Div([
    trades_number,
    trades_header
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
    id='trade_content')