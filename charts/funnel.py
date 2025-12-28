from PY_modules.parquet_files_import import funnel
from dash_directory.ConfigurationSets_for_Plots import *
import plotly.graph_objects as go

def fig_of_funnel():

    global funnel

    main_color = main_dark_blue
    connector_color = additional_color_bright_transit

    fig = go.Figure(go.Funnel(
        y=funnel.index,
        x=funnel['PEOPLE'],
        texttemplate="%{x}<br>%{customdata:.1f}%",
        customdata=funnel['%'],
        textposition="inside",
        marker=dict(color=main_color),
        connector=dict(line=dict(color=connector_color, width=0))
    ))

    fig.update_layout(
        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,
    )

    fig.update_layout(
        font=dict(
            size=24,
            family=base_font_family,
            color="#2C3E50"
        ),

        title=dict(
            text="Funnel",
            font=dict(
                color="#2C3E50",
                size=36,
            ),
            x=0.5
        )
    )

    fig.update_traces(
        textfont=dict(
            size=20,
            family=base_font_family,
            color="#F8F6F1"
        )
    )

    return fig