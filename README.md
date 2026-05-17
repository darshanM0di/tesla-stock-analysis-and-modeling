<p align="center">
	<img src="assets/banner.svg" alt="TSLA Stock Analysis banner" width="100%">
</p>

# TSLA Stock Analysis & Modeling

Tesla stock analysis notebook and lightweight Python project for cleaning data, exploring price behavior, and training baseline models.

## Highlights

- Jupyter notebook for analysis and modeling
- Reusable Python code in `src/`
- Raw data stored in `data/raw/`
- Simple training script in `scripts/`

## Project Layout

- `TSLA_analysis.ipynb` - main notebook
- `data/raw/TSLA_Stock.csv` - input data
- `src/` - reusable Python code
- `scripts/` - runnable scripts

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook TSLA_analysis.ipynb
```

## Notes

- The notebook reads the CSV from `data/raw/TSLA_Stock.csv`.
- Model artifacts are saved to `models/` when you run the training flow.
