# BMI Calculator

A small BMI calculator web app made with Python and Streamlit. It supports
metric and imperial measurements, shows a standard adult BMI category and an
estimated healthy-weight range, and charts calculations made during the current
browser session.

## Project structure

```text
.
├── app.py
├── bmi_calculator/
│   ├── __init__.py
│   └── calculations.py
├── tests/
│   └── test_calculations.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the requirements and start Streamlit:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) to open in
your browser.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Note

BMI is a general adult screening measure, not a medical diagnosis. It does not
account for factors such as age, pregnancy, or muscle mass. The app does not
save personal measurements beyond the active browser session.
