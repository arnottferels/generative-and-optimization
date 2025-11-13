import streamlit as st

st.set_page_config(
    page_title="Generative and optimization",
    page_icon=":slightly_smiling_face:",
    layout="wide",
)

nav = st.navigation(
    position="top",
    pages=[
        st.Page("pages/home.py", title="Home", icon=":material/home:", default=True),
        st.Page(
            "pages/random_stochastic_2d.py",
            title="2D Design Explorer (Random / Stochastic)",
            icon=":material/scatter_plot:",
            url_path="random-2d",
        ),
        st.Page(
            "pages/random_stochastic_3d.py",
            title="3D Design Explorer (Random / Stochastic)",
            icon=":material/scatter_plot:",
            url_path="random-3d",
        ),
        st.Page(
            "pages/nsga2_2d.py",
            title="2D Design Explorer (NSGA-II)",
            icon=":material/auto_awesome:",
            url_path="nsga2-2d",
        ),
        st.Page(
            "pages/nsga2_3d.py",
            title="3D Design Explorer (NSGA-II)",
            icon=":material/auto_awesome:",
            url_path="nsga2-3d",
        ),
    ],
)

nav.run()
