import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.core.problem import ElementwiseProblem
from pymoo.util.nds.non_dominated_sorting import NonDominatedSorting

from constants import (
    MIN_VAL,
    MAX_VAL,
    COLOR_DEFAULT,
    COLOR_PARETO,
    COLOR_SELECTED,
    MIN_DESIGNS,
    MAX_DESIGNS,
    DEFAULT_DESIGNS,
    MIN_SEED,
    MAX_SEED,
    DEFAULT_SEED,
    MIN_TOPN,
    MAX_TOPN,
    DEFAULT_TOPN,
    MIN_INDEX,
    MAX_INDEX,
    DEFAULT_INDEX,
)

st.title("2D Design Explorer (NSGA-II)")

with st.expander("Information", expanded=False):
    st.subheader("Steps to use")
    st.markdown(
        """
**Data:** The app runs NSGA-II to optimize rectangle designs for area (maximize) and perimeter (minimize).  

1. Adjust sliders to set the number of designs, seed, top N, and selected index.  
2. Check the JSON panel for detailed metadata of the selected design.  
3. View the 3D box to see `Width` x `Length` visually.  
4. Explore the [scatter plot](#scatter-plot) and [table](#table) to compare all designs and Pareto-optimal ones.  
"""
    )

    st.subheader("See also")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
**Random / Stochastic:**  
- [2D version](/random-2d)
- [3D version](/random-3d)  
"""
        )
    with col2:
        st.markdown(
            """
**NSGA-II MOO:**  
- [2D version](/nsga2-2d) (current page)  
- [3D version](/nsga2-3d)  
"""
        )

# --- Sliders ---
row1_col1, row1_col2 = st.columns([1, 2])

with row1_col1:
    st.subheader("Sliders")
    slider1_col, slider2_col = st.columns(2)
    with slider1_col:
        n_designs = st.slider(
            "Total designs",
            MIN_DESIGNS,
            MAX_DESIGNS,
            DEFAULT_DESIGNS,
            help="Set how many NSGA-II designs to generate.",
        )
    with slider2_col:
        seed = st.slider(
            "Seed",
            MIN_SEED,
            MAX_SEED,
            DEFAULT_SEED,
            help="Random seed for reproducibility.",
        )

    slider3_col, slider4_col = st.columns(2)
    with slider3_col:
        top_n = st.slider(
            "Top N",
            MIN_TOPN,
            MAX_TOPN,
            DEFAULT_TOPN,
            help="Number of top designs to display in plots and table.",
        )
    with slider4_col:
        sel_idx = st.slider(
            "Selected index",
            MIN_INDEX,
            MAX_INDEX,
            DEFAULT_INDEX,
            help="Select which design to highlight in JSON/3D view.",
        )


with row1_col2:
    sel_container_json, sel_container_3d = st.columns(2)

    if sel_idx >= top_n:
        st.warning(
            f"Selected Index ({sel_idx}) is greater than Top N ({top_n}). The selection will be ignored."
        )


# --- NSGA-II generation ---
class RectangleProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            n_constr=0,
            xl=np.array([MIN_VAL] * 2),
            xu=np.array([MAX_VAL] * 2),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        w, l = x
        area = w * l
        perimeter = 2 * (w + l)
        out["F"] = [-area, perimeter]


algo = NSGA2(pop_size=n_designs, eliminate_duplicates=True)
res = minimize(RectangleProblem(), algo, ("n_gen", 100), seed=seed, verbose=False)

X = res.X[:, 0]
Y = res.X[:, 1]
Area = np.round(X * Y, 2)
Perimeter = np.round(2 * (X + Y), 2)

# Pareto identification
pareto_idx = NonDominatedSorting().do(
    np.column_stack([-Area, Perimeter]), only_non_dominated_front=True
)

# Create DataFrame
df = pd.DataFrame(
    {
        "ID": np.arange(n_designs),
        "Width": X.round(2),
        "Length": Y.round(2),
        "Area": Area,
        "Perimeter": Perimeter,
    }
)
df["Solution"] = [
    "Pareto" if i in pareto_idx else "NonPareto" for i in range(n_designs)
]

# Top N selection
top_data = df.head(top_n).copy()
top_data["Label"] = "All Designs"
top_data.loc[top_data["Solution"] == "Pareto", "Label"] = "Pareto"
if 0 <= sel_idx < len(top_data):
    top_data.loc[top_data.index[sel_idx], "Label"] = "Selected"

color_map = {
    "All Designs": COLOR_DEFAULT,
    "Pareto": COLOR_PARETO,
    "Selected": COLOR_SELECTED,
}

# --- Selected json & 3D ---
if 0 <= sel_idx < len(top_data):
    sel = top_data.iloc[sel_idx]

    with sel_container_json:
        st.subheader("Selected (JSON)")
        st.json(sel.to_dict())

    with sel_container_3d:
        st.subheader("3D")
        W, L = sel["Width"], sel["Length"]
        z = 0
        fig = go.Figure()
        edges = [
            ([0, W], [0, 0], [z, z]),
            ([W, W], [0, L], [z, z]),
            ([W, 0], [L, L], [z, z]),
            ([0, 0], [L, 0], [z, z]),
        ]
        for xe, ye, ze in edges:
            fig.add_trace(
                go.Scatter3d(
                    x=xe,
                    y=ye,
                    z=ze,
                    mode="lines",
                    line=dict(color="green", width=5),
                    showlegend=False,
                )
            )
        interval = MAX_VAL / 3
        fig.update_layout(
            scene=dict(
                xaxis=dict(title="Width", range=[0, MAX_VAL], dtick=interval),
                yaxis=dict(title="Length", range=[0, MAX_VAL], dtick=interval),
                zaxis=dict(visible=False),
                aspectmode="manual",
                aspectratio=dict(x=1, y=1, z=0.1),
            ),
            margin=dict(l=0, r=0, b=0, t=0),
            height=300,
            showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)

# --- Scatter plot and table ---
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.subheader("Scatter Plot")
    spec = {
        "mark": {"type": "circle", "tooltip": True},
        "encoding": {
            "x": {"field": "Width", "type": "quantitative"},
            "y": {"field": "Length", "type": "quantitative"},
            "size": {
                "field": "Perimeter",
                "type": "quantitative",
                "title": "Perimeter",
            },
            "color": {
                "field": "Label",
                "type": "nominal",
                "scale": {
                    "domain": list(color_map.keys()),
                    "range": list(color_map.values()),
                },
                "title": "Label",
            },
            "opacity": {
                "field": "Area",
                "type": "quantitative",
                "scale": {
                    "domain": [top_data["Area"].min(), top_data["Area"].max()],
                    "range": [0.3, 1],
                },
            },
            "tooltip": [
                "ID",
                "Width",
                "Length",
                "Area",
                "Perimeter",
                "Solution",
                "Label",
            ],
        },
    }
    st.vega_lite_chart(top_data, spec, width="stretch", height=500)

with row2_col2:
    st.subheader("Table")
    st.dataframe(top_data, height=500)
