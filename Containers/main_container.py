from dash import html
from .Elements_of_main_container.all_elements import (
                                                     main_head,
                                                     KPIs ,
                                                     KPIs_second_row,
                                                     window_between_UE_and_charts,
                                                     # footer
                                                   )



main_container = html.Div([
    main_head,
    KPIs,
    KPIs_second_row,
    window_between_UE_and_charts,
    # footer
], id='main_container')


