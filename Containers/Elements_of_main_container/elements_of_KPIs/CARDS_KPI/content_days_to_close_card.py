from dash import html

days_to_close_number = html.H4(
            '0',
            style={
                    'margin': '0',
                    'padding': '0',
                    'fontSize': '26px',
                    'color': '#2C3E50',
            },
                    id='days_to_close_number'

)


days_to_close_header = html.H5(
                'Tage zum Abschl.',
                style={
                        'margin': '0',
                        'padding': '0',
                        'fontSize': '16px',
                        'color': '#63707D',
                        'font-weight': 'normal'
                },
                    id='days_to_close_header'
              )


days_to_close_content = html.Div([
    days_to_close_number,
    days_to_close_header,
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

    id='days_to_close_content'
)