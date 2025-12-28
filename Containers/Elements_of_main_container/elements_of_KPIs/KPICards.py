from dash import  html

from dash_directory.IMGs import (
                                  funnel_img,
                                  clients_img,
                                  AOV_img,
                                  calls_img,
                                  calendar_img,
                                  revenue_img,
                                  profit_img,
                                  trades_img,
                                  top_product_img,
                                  spend_img,
                                  lead_price_img,
                                  AOV_by_client_img,
                                  AOV_by_trade_img
                                 )


from .CARDS_KPI.content_AOV_card            import AOV_content
from .CARDS_KPI.content_clients_card        import clients_content
from .CARDS_KPI.content_conversion_card     import conversion_content
from .CARDS_KPI.content_calls_to_close_card import calls_to_close_content
from .CARDS_KPI.content_days_to_close_card  import days_to_close_content
from .CARDS_KPI.content_revenue_card        import revenue_content
from .CARDS_KPI.content_profit_card         import profit_content
from .CARDS_KPI.content_trades              import trade_content
from .CARDS_KPI.content_spends              import spends_content
from .CARDS_KPI.content_top_product         import top_product_content
from .CARDS_KPI.content_AOV_by_trade        import AOV_by_trade_content
from .CARDS_KPI.content_AOV_by_client       import AOV_by_B_content
from .CARDS_KPI.content_avg_price_of_lead   import price_content


def make_edge(with_img=None): #делает край на карточке KPI
    if with_img is None:
        return html.Div(
            [],
            style={
                'position': 'absolute',
                'right': '0',
                'top': '0',
                'height': '100%',
                'width': '60px',
                'background-color': '#C9A961',
                'border-radius': '0 6px 6px 0'
            }
        )
    else:
        return html.Div(
            [with_img],
            style={
                'position': 'absolute',
                'right': '0',
                'top': '0',
                'height': '100%',
                'width': '60px',
                'background-color': '#C9A961',
                'border-radius': '0 6px 6px 0',


                'display': 'flex',
                'justify-content': 'center',
                'align-items': 'center',
            }
        )



AOV_card  = html.Div([
    AOV_content,
    make_edge(with_img=AOV_img)
], id='AOV_card')

client_card  = html.Div([
    clients_content,
    make_edge(with_img=clients_img)
], id='clients_card')

Conversion_card  = html.Div([
    conversion_content,
    make_edge(with_img=funnel_img)
], id='conversion_card')

calls_to_close_card = html.Div([
    calls_to_close_content,
    make_edge(with_img=calls_img)
], id='calls_to_close_card')

avg_days_to_close =html.Div([
    days_to_close_content,
    make_edge(with_img=calendar_img)
], id='avg_days_to_close_card')

revenue_card = html.Div([
    revenue_content,
    make_edge(with_img=revenue_img)
], id='revenue_card')

cm_card =html.Div([
    profit_content,
    make_edge(with_img=profit_img)
], id='cm_card')


trades_card = html.Div([
    trade_content,
    make_edge(with_img=trades_img)
], id='trades_card')

top_product_card = html.Div([
    top_product_content,
    make_edge(with_img=top_product_img)
], id='top_product_card')

spends_card = html.Div([
    spends_content,
    make_edge(with_img=spend_img)
], id='spends_card')

lead_price_card = html.Div([
    price_content,
    make_edge(with_img=lead_price_img)
], id='lead_price_card')

AOV_by_clients_card = html.Div([
    AOV_by_B_content,
    make_edge(with_img=AOV_by_client_img)
], id='AOV_by_clients_card')

AOV_by_trade_card = html.Div([
    AOV_by_trade_content,
    make_edge(with_img=AOV_by_trade_img)
], id='AOV_by_trade_card')

