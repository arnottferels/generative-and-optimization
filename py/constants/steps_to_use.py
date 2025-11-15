from typing import Literal


def generate_steps(method: Literal["random", "nsga"], dimension: Literal[2, 3]) -> str:
    dim_label = "Width x Length" if dimension == 2 else "Width x Length x Height"

    if method == "random":
        data_text = (
            f"The app generates random `{dim_label}` values for multiple designs."
        )
        extra = (
            "Area and Perimeter are calculated automatically"
            if dimension == 2
            else "Volume and Surface Area are calculated automatically"
        )
    else:  # nsga
        design_type = "rectangle" if dimension == 2 else "box"
        data_text = f"The app runs NSGA-II to optimize {design_type} designs"
        extra = (
            "for area (maximize) and perimeter (minimize)"
            if dimension == 2
            else "for volume (maximize) and surface area (minimize)"
        )

    return f"""
**Data:** {data_text}. {extra}. Pareto-optimal designs are highlighted.
1. Adjust sliders to set the number of designs, seed, top N, and selected index.  
2. Check the JSON panel for detailed metadata of the selected design.  
3. View the 3D box to see `{dim_label}` visually.  
4. Explore the [scatter plot](#scatter-plot) and [table](#table) to compare all designs and Pareto-optimal ones.  
"""


STEPS_TO_USE_NSGA_2D = generate_steps("nsga", 2)
STEPS_TO_USE_NSGA_3D = generate_steps("nsga", 3)
STEPS_TO_USE_RANDOM_2D = generate_steps("random", 2)
STEPS_TO_USE_RANDOM_3D = generate_steps("random", 3)
