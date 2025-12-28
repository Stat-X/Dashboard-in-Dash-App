from dash import html


AOV_by_trade_number = html.H4('0',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#2C3E50',
                                'font-size': '26px'
                            },
                            id='AOV_by_trade_number')

AOV_by_trade_header = html.H5('AOV Geshäft',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#63707D',
                                'font-size': '20px',
                                'font-weight': 'normal'
                            },
                            id='AOV_by_trade_header')

AOV_by_trade_content = html.Div([
    AOV_by_trade_number,
    AOV_by_trade_header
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
    id='AOV_by_trade_content_card')