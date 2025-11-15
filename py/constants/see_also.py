from typing import Literal, Dict


def generate_see_also(
    method: Literal["random", "nsga"], dimension: Literal[2, 3]
) -> str:
    """
    Generate 'See also' markdown links for a page, similar to generate_steps.

    Args:
        method: 'random' or 'nsga'
        dimension: 2 or 3
    Returns:
        str: Markdown with links and current page highlighted
    """
    # Map URLs for all pages
    page_map = {
        "random": {2: "/random-2d", 3: "/random-3d"},
        "nsga": {2: "/nsga2-2d", 3: "/nsga2-3d"},
    }

    current_url = page_map[method][dimension]

    def format_links(links: Dict[int, str]) -> str:
        lines = []
        for dim, url in links.items():
            label = f"{dim}D version"
            if url == current_url:
                lines.append(f"- **{label} (current page)**")
            else:
                lines.append(f"- [{label}]({url})")
        return "\n".join(lines)

    md = (
        "**Random / Stochastic:**\n"
        f"{format_links(page_map['random'])}\n\n"
        "**NSGA-II MOO:**\n"
        f"{format_links(page_map['nsga'])}"
    )

    return md


SEE_ALSO_NSGA_2D = generate_see_also("nsga", 2)
SEE_ALSO_NSGA_3D = generate_see_also("nsga", 3)
SEE_ALSO_RANDOM_2D = generate_see_also("random", 2)
SEE_ALSO_RANDOM_3D = generate_see_also("random", 3)
