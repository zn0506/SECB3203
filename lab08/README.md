# SECB3203 Lab 8 - NumPy

Student: WONG ZI NING, A24CS0313

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/arrays.py` : cpm, log2p, zscore_rows, top_variable (my code, no loops)
- `data/counts_matrix.csv` : synthetic 12 genes x 6 samples count matrix (S01-S03 control, S04-S06 stressed)
- `tests/` : visible tests and my own tests (`test_lab08_arrays.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. Write here which gene is the most variable before and after log2p(cpm(counts)).

- **Before transformation:** `gene_I` is the most variable gene based on raw counts.
- **After transformation (`log2p(cpm(counts))`):** `gene_C` becomes the most variable gene, rising from 3rd to 1st place.

CPM normalisation adjusts for differences in sequencing depth, while log₂ transformation reduces the influence of large expression values. These transformations highlight the relative expression variability of `gene_C` between control and stressed samples.
