# TSLA Stock Analysis

## Layout

- `TSLA_analysis.ipynb` - main notebook
- `data/raw/TSLA_Stock.csv` - input data
- `src/` - reusable Python code
- `scripts/` - small runnable scripts

## Setup

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
jupyter notebook TSLA_analysis.ipynb
```

## Reproducibility
- For strict reproducibility, consider creating a pinned `requirements.txt` (e.g., `pandas==1.5.3`). Ask me to pin versions or produce an environment `pip freeze` output.

## Contact
If you'd like help pinning versions, adding a Dockerfile, or converting the notebook into a script, tell me which option you prefer.
