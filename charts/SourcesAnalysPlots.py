import plotly.express as px
from plotly.subplots import make_subplots

from dash_directory.ConfigurationSets_for_Plots import *



def fig_AVG_source(AVG_of_source):

    fig_AVG_source = px.bar(
        data_frame=AVG_of_source,
        labels={'value': 'AVG Price of Lead', 'index': 'Source'},
        text='value'
    )

    fig_AVG_source.update_layout(
        yaxis=dict(
            showgrid=False,
            showticklabels=False,
            title=''
        ),

        title=dict(
            text=title_AVG_source_analys,
            x=0.5,
            font=font_for_header[30]
        ),

        xaxis=dict(
            tickfont=font_for_AXES[20]
        ),

        showlegend=False,
        xaxis_title='',
        margin=dict(t=58, b=10),

    )

    fig_AVG_source.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,
    )

    fig_AVG_source.update_traces(
        marker_color = main_dark_blue,
        textposition='outside',
        cliponaxis=False,
        width=0.6,
        textfont=font_for_labels[26]
    )

    return fig_AVG_source


def fig_SUM_source(SUM_of_source):

    fig_SUM_source = px.bar(
        data_frame=SUM_of_source,
        x='Source',
        y='SUM_Lead_price',
        text='SUM_Lead_price',
    )

    fig_SUM_source.update_layout(
        yaxis=dict(showgrid=False, showticklabels=False, title=''),
        xaxis=dict(tickfont=font_for_AXES[20], title=''),
        title=dict(text=title_SUM_source_analys, x=0.5, font=font_for_header[30]),
        showlegend=False,
        margin=dict(t=58, b=10),
    )

    fig_SUM_source.update_traces(
        marker_color=main_dark_blue,
        texttemplate="%{y:.0f}K",
        textposition='outside',
        cliponaxis=False,
        width=0.6,
        textfont=font_for_labels[24]
    )

    fig_SUM_source.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,
    )

    return fig_SUM_source


def fig_Conversion_of_source(Conversion):

    fig_Conversion = px.bar(
        data_frame=Conversion,
        x='Source',
        y='Conversion',
        text='Conversion',
        labels={'Conversion': 'Conversion %', 'Source': 'Source'}
    )

    fig_Conversion.update_layout(
        yaxis=dict(
            showgrid=False,
            showticklabels=False,
            title='',

        ),
        title=dict(
            text=title_Conv_source_analys,
            font=font_for_header[30],
            x=0.5,
        ),

        xaxis=dict(
            tickfont=font_for_AXES[20],
            title='')
    )

    fig_Conversion.update_traces(
        marker_color=main_dark_blue,
        texttemplate="%{y:.1f}%",
        textposition='outside',
        cliponaxis=False,
        textfont=font_for_labels[24],
        width=0.6
    )

    fig_Conversion.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,
    )

    return fig_Conversion


def combine_plots_source_analys(fig_AVG_source, fig_SUM_source, fig_Conversion):
    fig = make_subplots(
        rows=2, cols=2,
        specs=[
            [{"type": "xy"}, {"type": "xy"}],
            [{"colspan": 2, "type": "xy"}, None]
        ],
        column_widths=[0.48, 0.48],
        row_heights=[0.55, 0.45],
        horizontal_spacing=0.1,
        vertical_spacing=0.2
    )

    for trace in fig_AVG_source.data:
        fig.add_trace(trace, row=1, col=1)

    for trace in fig_SUM_source.data:
        fig.add_trace(trace, row=1, col=2)

    for trace in fig_Conversion.data:
        fig.add_trace(trace, row=2, col=1)

    for col in [1, 2]:
        fig.update_yaxes(showgrid=False, showticklabels=False, title_text='', row=1, col=col)
        fig.update_xaxes(tickfont=font_for_AXES[16], row=1, col=col)

    fig.update_yaxes(
        tickfont=dict(size=12),
        showgrid=False,
        showticklabels=False,
        row=2, col=1
    )

    fig.update_xaxes(
        tickfont=font_for_AXES[20],
        showgrid=False,
        row=2, col=1
    )

    fig.update_layout(
        title_text='',
        title_x=0.5,
        title_font_size=28,
        showlegend=False,
        margin=dict(l=200, r=10, t=70, b=20),
        height=900,
        width=1200,
    )

    fig.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background
    )

    fig.update_layout(
        annotations=[
            dict(
                text=title_AVG_source_analys,
                x=0.14,
                y=1.05,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=font_for_header[20]
            ),
            dict(
                text=title_SUM_source_analys,
                x=0.93,
                y=1.05,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=font_for_header[20]
            ),
            dict(
                text=title_Conv_source_analys,
                x=0.45,
                y=0.4,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=font_for_header[20]
            )
        ]
    )

    return fig, fig_AVG_source, fig_SUM_source, fig_Conversion


