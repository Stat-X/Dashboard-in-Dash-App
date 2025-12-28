#--- Python modules ---
import warnings
warnings.filterwarnings('ignore')
from dash import Dash
from dash import Input, Output

# --- Data sources (PY_modules) ---
from PY_modules.import_Data_Sets           import deals, calls, contacts, spend
from PY_modules.timeseries_days_to_close   import get_range_of_avg_days_to_close
from PY_modules.timeseries_calls_to_close  import get_range_of_calls_to_close
from PY_modules.UE                         import show_UE_table_in_readable_format, get_num_of_trades
from PY_modules.UE_experiment_growth_point import show_experiment_table
from PY_modules.UE                         import get_top_product

# --- Dash containers and layout elements ---
from dash_directory.Containers.main_container                                                import main_container
from dash_directory.Containers.Elements_of_main_container.all_elements                       import UE_table, charts, full_ue
from dash_directory.Containers.Elements_of_main_container.elements_of_ue_table.ue_table_dash import create_table
from dash_directory.Containers.Elements_of_main_container.elements_of_ue_table.ue_table_dash import warning_of_no_data_for_concrete_product, warning_of_no_data_in_general

# --- Data processing / filtering ---
from dash_directory.filtered_df_for_callbacks import (
                                                        filtered_df,
                                                        calculate_sum_of_advertisement,
                                                        total_spends,
                                                        avg_price_of_lead,
                                                        is_no_filters
                                                     )

# --- Charts / figures ---
from dash_directory.charts.funnel              import fig_of_funnel
from dash_directory.charts.managers_efficiency import fig_manager_efficiency
from dash_directory.charts.payment_types       import fig_payment_types

# --- Other analysis functions ---
from dash_directory.SourcesAnalys import generate_all_plots

app = Dash(__name__,suppress_callback_exceptions=True)
app.layout = main_container

# the main callback for filters
@app.callback(
Output(component_id='clients_number', component_property='children'),
    Output(component_id='conversion_number', component_property='children'),
    Output(component_id='AOV_number', component_property='children'),
    Output(component_id='calls_to_close_number', component_property='children'),
    Output(component_id='days_to_close_number', component_property='children'),
    Output(component_id='revenue_number', component_property='children'),
    Output(component_id='profit_number', component_property='children'),
    Output(component_id='trades_number', component_property='children'),
    Output(component_id='top_product_text', component_property='children'),
    Output(component_id='spends_number', component_property='children'),
    Output(component_id='price_number', component_property='children'),
    Output(component_id='AOV_by_B_number', component_property='children'),
    Output(component_id='AOV_by_trade_number', component_property='children'),

    Input(component_id='quality_dropdown', component_property='value'),
    Input(component_id='product_dropdown', component_property='value'),
    Input(component_id='sla_dropdown', component_property='value'),
)
def change_KPIs(quality, product, sla):

    UE_df, filtered_deals = filtered_df(quality, product, sla)
    if UE_df.empty or filtered_deals.empty:
        return ['No Data'] * 13

    df_source_prices = calculate_sum_of_advertisement(filtered_deals, contacts, spend)

    trades = get_num_of_trades(filtered_deals)
    calls_to_close = get_range_of_calls_to_close(filtered_deals, calls.copy())
    days_to_close = get_range_of_avg_days_to_close(filtered_deals, calls.copy())
    Top_Product = get_top_product(UE_df)
    spends_with_this_filters = f'{int(total_spends(df_source_prices)/1000)}K €'
    avg_price_of_lead_with_this_filters = f'~{int(avg_price_of_lead(df_source_prices))} €'
    ue_row = UE_df[UE_df['Product'] == 'General_UE']

    if not ue_row.empty:
        B = int(ue_row['B'].iloc[0])
        AOV = int(ue_row['AOV'].iloc[0])
        Full_AC = int(ue_row['AC'].iloc[0])
        Profit = (ue_row['CM'].iloc[0] / 1_000_000).round(2)
        C1 = (ue_row['C1'].iloc[0] * 100).round(2)
        Revenue = (ue_row['Revenue'].iloc[0])

        AOV_by_trade = f'{round(Revenue / trades /1000,2)}K €' if trades > 0 else 'No Data'
        AOV_by_client = f'{round(Revenue / B /1000,2)}K €' if trades > 0 else 'No Data'
        B = f"{int(ue_row['B'].iloc[0])}"
        AOV = f"{int(ue_row['AOV'].iloc[0])}€"
        Revenue = f"{(ue_row['Revenue'].iloc[0] / 1_000_000).round(2)}M €"
        Full_AC = f"{int(ue_row['AC'].iloc[0] / 1000)}K €"
        Profit = f"{(ue_row['CM'].iloc[0] / 1_000_000).round(2)}M €"
        C1 = f"{(ue_row['C1'].iloc[0] * 100).round(2)}%"
        trades = f'{trades}'
    else:
        B = AOV = Revenue = Profit  = C1 = Full_AC = trades = Top_Product = AOV_by_trade = AOV_by_client = 'No data'

    if is_no_filters(quality, product, sla):
        spends_with_this_filters = Full_AC

    return (
        B,
        C1,
        AOV,
        calls_to_close,
        days_to_close,
        Revenue,
        Profit,
        trades,
        Top_Product,
        spends_with_this_filters,
        avg_price_of_lead_with_this_filters,
        AOV_by_client,
        AOV_by_trade
    )



@app.callback(
    Output(component_id='zone_for_table_container', component_property='children'),
    Input(component_id='quality_dropdown', component_property='value'),
    Input(component_id='product_dropdown', component_property='value'),
    Input(component_id='sla_dropdown', component_property='value'),
    Input(component_id='charts_or_ue', component_property='value'),
    Input(component_id='ue_options_radio', component_property='value'),
)
def show_ue_tables(quality, product, sla, current_panel, ue_option):


    if current_panel != 'ue' or not ue_option:
        return None

    UE_df, _ = filtered_df(quality, product, sla)

    if UE_df.empty:
        return warning_of_no_data_in_general

    if ue_option == 'general_ue':
        formatted_ue_df = show_UE_table_in_readable_format(UE_df)
        return create_table(formatted_ue_df)

    elif ue_option == 'web_dev':
        try:
            web_dev_df = show_experiment_table(UE_df, 'Web Developer')
            return create_table(web_dev_df)
        except Exception:
            return warning_of_no_data_for_concrete_product

    elif ue_option == 'dig_market':
        try:
            dig_markt = show_experiment_table(UE_df, 'Digital Marketing')
            return create_table(dig_markt)
        except Exception:
            return warning_of_no_data_for_concrete_product


    elif ue_option == 'ux_ui_des':
        try:
            uxui_des_df = show_experiment_table(UE_df, 'UX/UI Design')
            return create_table(uxui_des_df)
        except Exception:
            return warning_of_no_data_for_concrete_product

    return None


@app.callback(
    Output(component_id='quality_dropdown', component_property='options'),
    Output(component_id='quality_dropdown', component_property='value'),

    Output(component_id='product_dropdown', component_property='options'),
    Output(component_id='product_dropdown', component_property='value'),

    Output(component_id='sla_dropdown', component_property='options'),
    Output(component_id='sla_dropdown', component_property='value'),

    Input(component_id='quality_dropdown', component_property='value'),
    Input(component_id='product_dropdown', component_property='value'),
    Input(component_id='sla_dropdown', component_property='value'),
)
def update_filter_options(selected_quality, selected_product, selected_sla):
    df = deals.copy()


    if selected_quality and 'all' not in selected_quality:
        df = df[df['Quality'].isin(selected_quality)]
    if selected_product and 'all' not in selected_product:
        df = df[df['Product'].isin(selected_product)]
    if selected_sla and 'all' not in selected_sla:
        df = df[df['STATUS_SLA'].isin(selected_sla)]


    def make_options(col, exclude_nan=False):
        vals = df[col].dropna().unique()
        if exclude_nan:
            vals = [v for v in vals if str(v).lower() != 'nan']
        opts = [{'label': val, 'value': val} for val in sorted(vals)]
        opts.insert(0, {'label': 'All', 'value': 'all'})
        return opts

    quality_opts = make_options('Quality')
    product_opts = make_options('Product', exclude_nan=True)
    sla_opts = make_options('STATUS_SLA')


    def clean_value(selected, opts):
        valid = [o['value'] for o in opts]
        if not selected:
            return ['all']
        new_val = [v for v in selected if v in valid]
        return new_val if new_val else ['all']

    new_quality = clean_value(selected_quality, quality_opts)
    new_product = clean_value(selected_product, product_opts)
    new_sla = clean_value(selected_sla, sla_opts)

    return quality_opts, new_quality, product_opts, new_product, sla_opts, new_sla


@app.callback(
    Output(component_id='chart_zone', component_property='figure'),
    Input(component_id='chart_options', component_property='value'),
)

def update_chart_zone(choice):


    plot_avg_source, plot_sum_source, plot_Conversion_of_source = generate_all_plots()

    if choice == 'funnel':
        return fig_of_funnel()
    elif choice == 'manager_efficiency':
        return fig_manager_efficiency()
    elif choice == 'source_AVG_analys':
        return plot_avg_source
    elif choice == 'source_SUM_analys':
        return plot_sum_source
    elif choice == 'source_conversion_analys':
        return plot_Conversion_of_source
    elif choice == 'payment_methods':
        return fig_payment_types()


@app.callback(
    Output(component_id='window_between_UE_and_charts', component_property='children'),
    Input(component_id='charts_or_ue', component_property='value'),
)
def switch_container(value):
    if value == 'charts':
        return charts
    return full_ue


if __name__ == '__main__':
    app.run(debug=True, port=8060)







