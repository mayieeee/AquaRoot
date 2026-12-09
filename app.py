import os
os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'

import streamlit as st
from ui import pages
from ui.theme import inject_theme

st.set_page_config(layout='wide', page_title='H₂Opti', page_icon=':material/water_drop:')
inject_theme()
PAGES = {
    'Home': pages.home_page, 'General Solver': pages.general_solver_page,
    'Wastewater': pages.wastewater_page, 'Pollutant Decay': pages.pollutant_decay_page,
    'River Pollution': pages.river_pollution_page, 'How to use': pages.how_to_page,
}
ICONS = {
    'Home': 'home', 'General Solver': 'function', 'Wastewater': 'water_drop',
    'Pollutant Decay': 'science', 'River Pollution': 'waves', 'How to use': 'help',
}
st.sidebar.markdown(
    '<div class="brand"><div class="brand-mark"></div><div>'
    '<div class="brand-name">H₂Opti</div>'
    '<div class="brand-tag">Newton–Raphson</div></div></div>'
    '<div class="side-label">Menu</div>', unsafe_allow_html=True)
page = st.sidebar.radio('Page', list(PAGES), key='navigation', label_visibility='collapsed',
                        format_func=lambda name: f':material/{ICONS[name]}: {name}')
st.sidebar.caption('CCS 239 \u00b7 Topic 6')
PAGES[page]()
