from dash import dash_table, html
from PY_modules.import_Data_Sets import UE_df


zone_for_table = html.Div([], id='zone_for_table_container')

warning_of_no_data_for_concrete_product = html.Div(
    ['⚠ No data. You do not have this product in the filter above. Reset the filter and try again.'],
    style={'margin': '0px', 'padding': '0px'},

    id='warning_of_no_data_for_concrete_product')

warning_of_no_data_in_general = html.Div(
['⚠ No data. You do not have such data in datasets. Reset the filter and try again.'],
    style={'margin': '0px', 'padding': '0px'},

    id='warning_of_no_data_in_general'
)

def create_table(ready_table_for_displaying):
    table = dash_table.DataTable(
        data=ready_table_for_displaying.to_dict('records'),
        columns=[{'name': i, 'id': i} for i in ready_table_for_displaying.columns],

        style_table={
            'width': '100%',
            'maxWidth': '100%',
            'margin': '20px auto',
            'backgroundColor': '#F8F6F1',
            'overflow': 'hidden',
            'borderRadius': '16px',
            'boxShadow': '2px 5px 10px rgba(0,0,0,0.1)'
        },
        style_cell={
            'textAlign': 'center',
            'fontFamily': 'Old Standard TT',
            'fontSize': 20,
            'color': '#2C3E50',
            'backgroundColor': '#F8F6F1',
            'padding': '8px'
        },
        style_header={
            'backgroundColor': '#DBB969',
            'fontWeight': 'bold',
            'color': '#194759',
            'fontSize': 22,
            'borderRadius': '8px 8px 0 0'
        },
        style_data_conditional=[
            {
                'if': {'row_index': 'odd'},
                'backgroundColor': '#E8E4DC'
            }
        ]

    )
    return table
