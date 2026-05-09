# Customer 100 Dashboard

This project cleans the `customers-100.csv` dataset with pandas, fills missing values with `0`, exports a cleaned CSV, creates a country-count chart, and serves an interactive Streamlit dashboard.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\clean_data.py
streamlit run app.py
```

## Outputs

- `data/customers-100-cleaned.csv`
- `outputs/customers-by-country.png`
- Streamlit dashboard in `app.py`
