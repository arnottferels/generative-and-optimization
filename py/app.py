import streamlit as st
from constants.nav_pages import NAV_PAGES

st.set_page_config(
    page_title="Generative and optimization",
    layout="wide",
)


# Build st.Page objects from the dict
pages_dict = {}
for section, page_list in NAV_PAGES.items():
    pages_dict[section] = [
        st.Page(
            page["file"],
            title=page["title"],
            icon=page["icon"],
            default=page.get("default", False),
            url_path=page.get("url_path"),
        )
        for page in page_list
    ]

nav = st.navigation(
    position="top",
    pages=pages_dict,
)

nav.run()
