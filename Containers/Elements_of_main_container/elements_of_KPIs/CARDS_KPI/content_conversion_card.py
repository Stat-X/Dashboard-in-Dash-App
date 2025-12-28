from dash import html


conversion_number = html.H4('0',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#2C3E50',
                                'font-size': '26px'
                            },
                            id='conversion_number')

conversion_header = html.H5('Koversion',
                            style={
                                'margin': '0',
                                'padding': '0',
                                'color': '#63707D',
                                'font-size': '20px',
                                'font-weight': 'normal'
                            },
                            id='conversion_header')

conversion_content = html.Div([
    conversion_number,
    conversion_header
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
    id='conversion_content_card')