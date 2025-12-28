from dash import  html



clients_number = html.H4('0', id='clients_number', style={
    'margin': '0',
    'padding': '0',
    'color': '#2C3E50',
    'font-size': '26px'
})

clients_header = html.H5('Kunden', id='clients_header', style={
    'margin': '0',
    'padding': '0',
    'color': '#63707D',
    'font-size': '20px',
    'font-weight': 'normal'
})

clients_content = html.Div([
    clients_number,
    clients_header
], id='clients_content_card', style={
    'display': 'flex',
    'flex-direction': 'column',
    'justify-content': 'center',
    'align-items': 'flex-start',
    'padding-left': '10px',
    'height': '100%',
    'width': 'calc(100% - 20px)'
})