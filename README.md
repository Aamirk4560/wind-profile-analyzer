# 🌬️ Wind Profile Analyzer

A Streamlit app that plots how wind speed changes with height.

## Features

- Type measurements in or upload a CSV file
- Interactive Plotly chart with adjustable line and marker styles
- Shows the mean wind speed and the height with the strongest wind

## How it works

A CSV needs the columns `Height` (m) and `Wind Speed` (m/s). Capital letters and extra spaces in the names do not matter. Rows with missing values are skipped.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/wind-profile-analyzer.git
cd wind-profile-analyzer
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens at http://localhost:8501.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface and chart |
| `profile_data.py` | Reading and checking measurements |
| `test_profile_data.py` | Tests |

## Tests

```bash
pip install pytest
python -m pytest
```

## License

MIT. See [LICENSE](LICENSE).

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
