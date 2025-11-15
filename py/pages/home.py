import streamlit as st
from constants.metadata import (
    AUTHOR,
    GITHUB_REPO_PROJECT_OVERVIEW,
    GITHUB_REPO_PYTHON_CODE,
    GITHUB_REPO_GRASSHOPPER_FILES,
    GITHUB_REPO_COURSE_DOCS,
)
from constants.metadata import GITHUB_REPO
from components.footer import footer
from constants.nav_pages import NAV_PAGES

# Page configuration
st.set_page_config(
    page_title="Home",
    page_icon=":house:",
    layout="centered",
    initial_sidebar_state="auto",
)

# Main title
st.title("Generative and Optimization")


# Build a markdown list of pages, excluding Home
def nav_pages_md(nav_dict):
    lines = []
    for section, pages in nav_dict.items():
        section_lines = []
        for page in pages:
            title = page.get("title", "Untitled")
            if title.lower() == "home":
                continue
            url = page.get("url_path", "#")
            section_lines.append(f"- [{title}]({url})")
        if section_lines:
            if section:
                lines.append(f"**{section}:**")
            lines.extend(section_lines)
            lines.append("")
    return "\n".join(lines)


# Introduction section
st.markdown(
    f"""
Hello and welcome! This is a learning environment for exploring generative design and optimization.  
The page is still evolving, but you can start exploring examples and tools using the navbar above or by checking the starter examples below.

{nav_pages_md(NAV_PAGES)}

You can also check out the [GitHub repository]({GITHUB_REPO}) to view the source code or contribute.
"""
)


# Quick links section
st.markdown("---")
st.subheader("Quick Links")
st.markdown(
    f"""
Here are some useful places to get started:

- [Project Overview]({GITHUB_REPO_PROJECT_OVERVIEW})  
- [Python Code Examples]({GITHUB_REPO_PYTHON_CODE})  
- [Grasshopper Files]({GITHUB_REPO_GRASSHOPPER_FILES})  
- [Course Notes & Documentation]({GITHUB_REPO_COURSE_DOCS})  
"""
)


# Status / work-in-progress section
st.markdown("---")
st.subheader("Current Status")
st.info(
    """
This project is actively under development:  

- New interactive examples will be added soon.  
- Visualizations and optimization tools are coming.  
- Documentation and guides are being continuously updated.  
"""
)

footer(AUTHOR)
