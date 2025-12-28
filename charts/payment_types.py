from PY_modules.parquet_files_import import group_paym_methods
from dash_directory.ConfigurationSets_for_Plots import *
import plotly.express as px



def fig_payment_types():
    colors = ['#1b4965', '#3b6f86']

    fig = px.pie(
        data_frame=group_paym_methods,
        values='count',
        names='Predicted_Payment_Type',
        color='Predicted_Payment_Type',
        color_discrete_sequence=colors
    )

    fig.update_layout(
        title=dict(
            text=title_payment_type,
            x=0.5, y=0.97,
            font=dict(
                size=30,
                family=base_font_family,
                color='#2C3E50'
            )
        ),
        font=dict(family=base_font_family),

        paper_bgcolor=transparent_background,
        plot_bgcolor=transparent_background,
    )

    fig.update_traces(
        textposition='inside',
        marker=dict(),
        showlegend=False,
        textinfo='label+percent',
        textfont=font_for_labels[20]
    )

    return fig