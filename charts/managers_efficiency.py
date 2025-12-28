from PY_modules.parquet_files_import import manager_efficiency
from dash_directory.ConfigurationSets_for_Plots import *
import plotly.express as px


def fig_manager_efficiency():
    global manager_efficiency

    fig = px.bar(data_frame=manager_efficiency, x=manager_efficiency.index, y='normallization', text='normallization')

    fig.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,

        yaxis=dict(
            showgrid=False,
            title='',
            showticklabels=False
        ),

        xaxis=dict(
            title='',
            tickfont=font_for_AXES[20]
        ),

        title=dict(
            text=title_manager_efficiency,
            font=font_for_header[30],
            x=0.5
        )
    )


    fig.update_traces(
        textposition='outside',
        cliponaxis=False,
        textfont=font_for_labels[22],
        marker_color = main_dark_blue,
        texttemplate="%{y:.0f}%",
    )


    return fig