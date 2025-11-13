# Local Setup

This project uses Python. Download it here:
[https://www.python.org/downloads/](https://www.python.org/downloads/)

Python code is in the `py` folder.

## Steps (Windows)

```powershell
cd py

# create virtual environment
python -m venv venv

# activate environment
venv\Scripts\activate

# install dependencies
python -m pip install -r requirements.txt

# run the app
streamlit run app.py
```

## Notes

- Python files are in the `py` folder.
- Grasshopper files are in the `gh` folder.
- Course notes are in the `docs` folder.
- Commands above are for Windows. On macOS or Linux, activate the environment with:

  ```bash
  source venv/bin/activate
  ```
