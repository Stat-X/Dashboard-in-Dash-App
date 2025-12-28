from dash import html, dcc


#this is a container where all charts are while using a charts panel

a_chart_container =dcc.Graph(
    figure={},
    id='chart_zone',

    style={
        'width': '1430px',
        'height': 'calc(100% - 80px)'
    }
)

