import streamlit as st
import datetime
from typing import Union, List
from constants.metadata import (
    GITHUB_REPO_COURSE_DOCS,
    GITHUB_REPO_GRASSHOPPER_FILES,
    GITHUB_REPO_PROJECT_OVERVIEW,
    GITHUB_REPO_PYTHON_CODE,
)

FOOTER_LINKS = {
    "GitHub": GITHUB_REPO_PROJECT_OVERVIEW,
    "Python code": GITHUB_REPO_PYTHON_CODE,
    "Grasshopper files": GITHUB_REPO_GRASSHOPPER_FILES,
    "Docs": GITHUB_REPO_COURSE_DOCS,
}


def footer(authors: Union[str, List[str]]):
    """Display a simple footer at the bottom of a page.

    Args:
        authors: Single author name, a list of author names, or an empty list.
    """
    year = datetime.datetime.now().year

    # Normalize authors to a readable string
    if isinstance(authors, list):
        if not authors:
            authors_str = "The team"
        elif len(authors) == 1:
            authors_str = authors[0]
        else:
            authors_str = ", ".join(authors[:-1]) + " and " + authors[-1]
    else:
        authors_str = authors

    footer_text = f"© {year} {authors_str}. All rights reserved.\n\n"

    links_md = " | ".join(f"[{label}]({url})" for label, url in FOOTER_LINKS.items())
    footer_text += links_md

    st.markdown("---")
    st.markdown(footer_text, unsafe_allow_html=True)
