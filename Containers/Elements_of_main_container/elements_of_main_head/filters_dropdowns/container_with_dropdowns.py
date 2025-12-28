from dash import html

from .quality_filter import quality_dropdown
from .product_filter import product_dropdown
from .sla_filter     import sla_dropdown
from .switch_buttons import container_of_switcher


#here are filter dropdowns, which are in the head-part of the Dash

all_filters = html.Div([
    quality_dropdown,
    product_dropdown,
    sla_dropdown,
    container_of_switcher
], id='all_filters')