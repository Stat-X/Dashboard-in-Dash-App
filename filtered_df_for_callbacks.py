import pandas as pd
from PY_modules.UE import get_unit_economy
from PY_modules.import_Data_Sets import deals, contacts, spend

from dash_directory.SourcesAnalys import(

    join_contacts_deals,
    prepare_data_for_join_contacts_deals,
    get_SUM_price_of_source,
    group_spend_by_date_source,
    group_contact_by_date_source,
    get_date_source_spends,
    calc_price_of_lead

)


def filtered_df(quality, product, sla):
    """
      Filters the dataset based on the main dropdown filters.

      This function regulates the current state of the data (the active context)
      according to the user's selection in the dropdowns.
    """
    filtered_deals = deals.copy()
    mask = pd.Series(True, index=filtered_deals.index) #маска накопления фильтров

    if 'all' in quality: #if <all> in a filter - do not do filtering and show everything
        pass
    else:
        mask &= filtered_deals['Quality'].isin(quality)

    if 'all' in product:
        pass
    else:
        mask &= filtered_deals['Product'].isin(product)

    if 'all' in sla:
        pass
    else:
        mask &= filtered_deals['STATUS_SLA'].isin(sla)

    filtered_deals = filtered_deals[mask]

    UE_df = get_unit_economy(filtered_deals, spend.copy(deep=True), contacts.copy(deep=True))

    return UE_df, filtered_deals

def is_no_filters(quality, product, sla):
    if 'all' in quality and 'all' in product and 'all' in sla:
        return True


def calculate_sum_of_advertisement(deals, contacts, spend):
    contacts_for_join = contacts.copy(deep=True)
    deals_for_join = deals.copy(deep=True)
    spend_for_join = spend.copy(deep=True)

    contacts_for_join, spend_for_join = prepare_data_for_join_contacts_deals(contacts_for_join, spend_for_join)

    joined_contact_deals = join_contacts_deals(contacts_for_join, deals_for_join)

    grouped_spend_by_date_and_source = group_spend_by_date_source(spend_for_join)
    group_contact_by_date_and_source = group_contact_by_date_source(joined_contact_deals)

    df_spends_by_source = get_date_source_spends(group_contact_by_date_and_source, grouped_spend_by_date_and_source)

    return df_spends_by_source

def total_spends(df_spends_by_source):
    return df_spends_by_source['Spend'].sum()

def avg_price_of_lead(df_spends_by_source):
    return calc_price_of_lead(df_spends_by_source)['Price_Of_lead'].mean()
