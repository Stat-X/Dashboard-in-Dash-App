from dash import html
# from dash import dash_table

# --- Main header elements ---
from .elements_of_main_head.main_head_building import upper_part, lower_part

# --- KPI card components ---
from .elements_of_KPIs.KPICards import (
    AOV_card,
    Conversion_card,
    client_card,
    calls_to_close_card,
    avg_days_to_close,
    revenue_card,
    cm_card,
    trades_card,
    top_product_card,
    spends_card,
    AOV_by_clients_card,
    AOV_by_trade_card,
    lead_price_card
)

# --- Charts container elements ---
from .elements_of_charts_container.header_and_filter_panel import container_with_header_and_filter_panel
from .elements_of_charts_container.chart_zone              import a_chart_container

# --- UE table container elements ---
from .elements_of_ue_table.ue_header_and_filter_panel import ue_container_with_header_and_filter_panel
from .elements_of_ue_table.ue_table_dash              import zone_for_table

from dash_directory.IMGs import MetricsTree_img, HADI_img, AB_tests_img



main_head = html.Div([
    upper_part,
    lower_part,
], id='main_head')


KPIs = html.Div([
    client_card,
    Conversion_card,
    AOV_card,
    calls_to_close_card,
    avg_days_to_close,
    revenue_card,
    cm_card
], id='KPIs')

KPIs_second_row = html.Div([
    trades_card,
    top_product_card,
    spends_card,
    lead_price_card,
    AOV_by_clients_card,
    AOV_by_trade_card
], id='KPIs_second_row')

#this is an empty window, where one puts a container either with charts or with Unit Economy
window_between_UE_and_charts = html.Div(id='window_between_UE_and_charts')

UE_table = html.Div([
    ue_container_with_header_and_filter_panel,
    zone_for_table
], id='ue_table_container')

metrics_tree = html.Div([MetricsTree_img], id='metrics_tree')

AB_tests = html.Div([HADI_img, AB_tests_img], id='AB_tests')

full_ue = html.Div([
    UE_table,
    metrics_tree,
    AB_tests
], id='full_ue')

charts = html.Div([
    container_with_header_and_filter_panel,
    a_chart_container,
], id='charts')







footer = html.Div()