from PY_modules.UE import date_normalization
from dash_directory.charts.SourcesAnalysPlots import (
                                                      fig_AVG_source,
                                                      fig_Conversion_of_source,
                                                      fig_SUM_source
                                                     )



def fig_of_add_source_analys(AVG_of_source, SUM_of_source, Conversion):

    plot_avg_source = fig_AVG_source(AVG_of_source)
    plot_sum_source = fig_SUM_source(SUM_of_source)
    plot_Conversion_of_source = fig_Conversion_of_source(Conversion)

    return plot_avg_source, plot_sum_source, plot_Conversion_of_source



def get_Conversion_of_source(joined_contacts_deals):

    Conversion_of_source = (joined_contacts_deals
                                                .groupby(['Source', 'Stage'])
                                              .size()
                                            .unstack()
                                          .assign(Conversion=lambda df: df.get('Payment Done', 0) / df.sum(axis=1) * 100)
                                        .round(1)
                                      .reset_index()[['Source', 'Conversion']]
                                    .sort_values(by='Conversion', ascending=False)
    )

    Conversion_of_source = Conversion_of_source[Conversion_of_source['Conversion'] > 0]

    return Conversion_of_source



def get_AVG_price_of_source(joined_contacts_deals):

    AVG_LEADprice_by_SOURCE = (
                                joined_contacts_deals
                                                .groupby('Source')['Price_Of_lead']
                                              .mean()
                                            .to_frame()
                                          .dropna()
                                        .sort_values(
                                            'Price_Of_lead',
                                            ascending=False
                                        )

                                        .round(2)
                                       .rename(
                                            columns={'Price_Of_lead': 'AVG_Lead_price'}
                                        )
                                     )


    AVG_LEADprice_by_SOURCE = (
                                AVG_LEADprice_by_SOURCE[
                                                        AVG_LEADprice_by_SOURCE['AVG_Lead_price'] > 0
                                                       ]
                              )


    return AVG_LEADprice_by_SOURCE


def get_SUM_price_of_source(joined_contacts_deals):

    SUM_LEADprice_by_SOURCE = (
                                joined_contacts_deals
                                                 .groupby('Source')['Price_Of_lead']
                                               .sum()
                                             .to_frame()
                                           .dropna()
                                         .sort_values(
                                                     'Price_Of_lead',
                                                      ascending=False
                                           )

                                            .round(2)
                                          .rename(
                                                columns={'Price_Of_lead': 'SUM_Lead_price'}
                                           )
                                )

    SUM_LEADprice_by_SOURCE = (
                                SUM_LEADprice_by_SOURCE[SUM_LEADprice_by_SOURCE['SUM_Lead_price'] > 0]

                            .assign(
                                    SUM_Lead_price=lambda df: (df['SUM_Lead_price'] / 1000).round(0),
                                    **{'units_of_measurement': 'K'}
                            )

                                .round({'SUM_Lead_price': 0})
                              .astype({'SUM_Lead_price': 'float64'})
                            .reset_index()
    )

    return SUM_LEADprice_by_SOURCE



def prepare_data_for_join_contacts_deals(contacts, spend):
    import pandas as pd

    contacts = contacts.copy(deep=True)
    spend = spend.copy(deep=True)

    contacts['_New_cr_time_'] = contacts['Created_Time']
    contacts, spend = date_normalization(contacts, spend)

    return contacts, spend


def get_dfs_for_plots(joined_contacts_deals):
    AVG_of_source = get_AVG_price_of_source(joined_contacts_deals)
    SUM_of_source = get_SUM_price_of_source(joined_contacts_deals)
    Conversion = get_Conversion_of_source(joined_contacts_deals)
    return fig_of_add_source_analys(AVG_of_source, SUM_of_source, Conversion)


def result_of_analys_of_sources(contacts, deals, spend):
    from PY_modules.parquet_files_import import group_contact

    contacts, spend = prepare_data_for_join_contacts_deals(contacts, spend)

    joined_contacts_deals = join_contacts_deals(contacts, deals)

    # group_contact_by_date_source(joined_contacts_deals)          #after saving in parquet there is no necessity of this row. Do not comment out, because you will brake the code

    grouped_contact_by_date_source = group_contact

    grouped_spend_by_date_source = group_spend_by_date_source(spend)

    date_source_spends = get_date_source_spends(grouped_contact_by_date_source,grouped_spend_by_date_source)

    date_source_spends  = calc_price_of_lead(date_source_spends)

    joined_contacts_deals = fill_prices(joined_contacts_deals, date_source_spends)

    return get_dfs_for_plots(joined_contacts_deals)


def join_contacts_deals(contacts, deals):
    try:
        df_joined_ContDeals = (
                               contacts
                               .merge(deals,
                                      left_on='_New_cr_time_',
                                      right_on='Created_Time',
                                      how='inner',
                                      suffixes=('_CONTACT', '_DEALS'
                                                )
                                      )
                               )


        df_joined_ContDeals = (df_joined_ContDeals[
                                                   [
                                                    'Id_CONTACT',
                                                    '_New_cr_time_',
                                                    'Initial_Amount_Paid',
                                                    'Months_of_study',
                                                    'Created_Time_CONTACT',
                                                    'Stage',
                                                    'Quality',
                                                    'SLA',
                                                    'STATUS_SLA',
                                                    'Source'
                                                   ]
                                                  ]
                                                )



        return df_joined_ContDeals
    except Exception as e:
        raise RuntimeError(f"join_contacts_deals() failed: {e}")


def group_contact_by_date_source(df_joined_ContDeals):   #after saving in parquet there is no necessity of it. Do not comment out, because you will brake the code

    # BASEDIR = Path(__file__).parent
    # DATADIR = BASEDIR.parent / 'ParquetFiles'
    # DATADIR.mkdir(parents=True, exist_ok=True)

    df_GR_contacts_source = (
                            df_joined_ContDeals
                               .groupby(['Created_Time_CONTACT', 'Source'])
                             .size()
                           .to_frame('Count_ID')
                         .reset_index()
    )

    # df_GR_contacts_source.to_parquet(DATADIR / 'GR_contacts.parquet')

    return df_GR_contacts_source

def group_spend_by_date_source(spend):

    df_GR_spend = (
                    spend
                     .groupby(['Date', 'Source'])['Spend']
                   .sum()
                 .reset_index()
    )
    return df_GR_spend


def get_date_source_spends(group_contact_by_date_source, group_spend_by_date_source):

    df_GR = group_contact_by_date_source.merge(
        group_spend_by_date_source,
        left_on=['Created_Time_CONTACT', 'Source'],
        right_on=['Date', 'Source'],
        how='left'
    )

    return df_GR


def calc_price_of_lead(df_GR):
    df_GR['Price_Of_lead'] = df_GR['Spend'] / df_GR['Count_ID']
    return df_GR


def fill_prices(join_contacts_deals, df_GR):

    df_joined_ContDeals = join_contacts_deals.merge(
        df_GR[['Created_Time_CONTACT', 'Source', 'Price_Of_lead']],
        on=['Created_Time_CONTACT', 'Source'],
        how='left'
    )

    return df_joined_ContDeals


def load_data():
    from PY_modules.import_Data_Sets import contacts, deals, spend
    return contacts.copy(), deals.copy(), spend.copy()

def generate_all_plots():
    contacts, deals, spend = load_data()
    return result_of_analys_of_sources(contacts, deals, spend)
