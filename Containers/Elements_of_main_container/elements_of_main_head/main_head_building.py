from dash import html
from .filters_dropdowns.container_with_dropdowns import all_filters
from dash_directory.IMGs import img_of_filter_in_lower_part_of_main_header

upper_part_header = html.H1(
    "Daten-App für den Verkauf von IT-Kursen", id='upper_part_header'
)

upper_part_subheader = html.H1(
    "Diese App wird uns die wichtigsten Kennzahlen dieses Geschäfts sowie nützliche Erkenntnisse zeigen", id='upper_part_subheader'
)

created_by = html.H1(
    'Erstellt von: Lysota Yurii', id='created_by', className="outlined-box"
)

email = html.H1(
    'E-mail: evgenura881@gmail.com', id='email', className="outlined-box"
)

linkedin = html.H1(
    'Linkedin: www.linkedin.com/in/yurii-lysota', id='linkedin', className="outlined-box"
)


upper_part_footer = html.Div([
    created_by,
    email,
    linkedin,
],id='upper_part_footer_')



upper_part = html.Div([
    upper_part_header,
    upper_part_subheader,
    upper_part_footer
],id='upper_part_of_main_head')



text_near_image_in_lower_part_of_main_header = html.H1(
    'Filter:',
    id='text_near_image_of_filters'
)

filter_image_text_container = html.Div([
    img_of_filter_in_lower_part_of_main_header,
    text_near_image_in_lower_part_of_main_header
], id='img_and_text_of_filters')


lower_part = html.Div([
    filter_image_text_container,
    all_filters
],id='lower_part_of_main_head')




