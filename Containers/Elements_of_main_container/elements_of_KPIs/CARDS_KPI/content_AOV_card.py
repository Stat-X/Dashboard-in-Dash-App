from dash import  html



AOV_number = html.H4('0', id='AOV_number', style={
    'margin': '0',
    'color': '#2C3E50',
    'font-size': '26px'
})

AOV_header = html.H5('AOV', id='AOV_header', style={
    'margin': '0',
    'padding': '0',
    'color': '#63707D',
    'font-size': '20px',
    'font-weight': 'normal'
})

AOV_content = html.Div([
    AOV_number,
    AOV_header
], id='AOV_content_card', style={
    'display': 'flex',
    'flex-direction': 'column',
    'justify-content': 'center',
    'align-items': 'flex-start',
    'padding-left': '10px',
    'height': '100%',
    'width': 'calc(100% - 20px)'
})