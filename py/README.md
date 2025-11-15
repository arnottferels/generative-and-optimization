# Demo

Try the demo [here](https://generative-and-optimization.streamlit.app/).

# Local Setup

This project uses Python. Download it here:  
[https://www.python.org/downloads/](https://www.python.org/downloads/)

Python code is in the `py` folder.

## Steps

The steps below are for Windows; adjust paths for macOS or Linux as needed.

```powershell
cd py

# create virtual environment using Python 3.13
py -3.13 -m venv venv

# activate environment
.\venv\Scripts\activate

# install dependencies
python -m pip install -r requirements.txt

# run the app
streamlit run app.py
```

## General Notes

- See the main [README](../README.md) for the full project overview.
- Python code and setup files are in the `py` folder. See [README](../py/README.md) for details.
- Grasshopper definitions are in the `gh` folder. See [README](../gh/README.md) for details.
- Course notes are in the `docs` folder. See [README](../docs/README.md) for details.
