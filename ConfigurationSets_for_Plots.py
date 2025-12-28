base_font_family = 'Old Standard TT'
bold_base_font_family = 'Old Standard TT, Bold'

font_for_header = {
    size: dict(size=size, family=f"{base_font_family} bold")
    for size in range(12, 31)
}

font_for_labels = {
    size: dict(size=size, family=base_font_family)
    for size in range(12, 31)
}

font_for_AXES = {
    size: dict(size=size, family=base_font_family)
    for size in range(12, 31)
}


title_AVG_source_analys = 'AVG price for one Lead by Source, $'
title_SUM_source_analys = 'SUM Price of Lead by Source, $'
title_Conv_source_analys = "Conversion by Source"
title_manager_efficiency = 'Managers efficiency'
title_payment_type = 'Payment Types'


transparent_background = 'rgb(0, 0, 0,0)'
main_dark_blue = '#1b4965'
additional_color_bright_transit = '#3b6f86'