from typing import Final

NAV_PAGES: Final = {
    "": [
        {
            "file": "pages/home.py",
            "title": "Home",
            "icon": ":material/home:",
            "default": True,
            "url_path": "",
        }
    ],
    "Random Stochastic": [
        {
            "file": "pages/random_stochastic_2d.py",
            "title": "2D Design Explorer",
            "icon": ":material/scatter_plot:",
            "default": False,
            "url_path": "random-2d",
        },
        {
            "file": "pages/random_stochastic_3d.py",
            "title": "3D Design Explorer",
            "icon": ":material/scatter_plot:",
            "default": False,
            "url_path": "random-3d",
        },
    ],
    "NSGA-II": [
        {
            "file": "pages/nsga2_2d.py",
            "title": "2D Design Explorer",
            "icon": ":material/auto_awesome:",
            "default": False,
            "url_path": "nsga2-2d",
        },
        {
            "file": "pages/nsga2_3d.py",
            "title": "3D Design Explorer",
            "icon": ":material/auto_awesome:",
            "default": False,
            "url_path": "nsga2-3d",
        },
    ],
}
