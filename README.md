# Glasgow Electricity Analysis

This project is a Python package extracted from a Jupyter notebook analyzing Glasgow weather and energy data. It contains data generation, preprocessing, model-building utilities, and a small CLI script to run the analysis.

Quick start

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the example script (no training by default):

```bash
python scripts/run_analysis.py --out-dir data --save-csv
```

Files of interest

- `src/glasgow_electricity`: package source
- `notebooks/original_glasgow_electricity_analysis.ipynb`: original notebook

License: MIT
