# Job Market Analysis

This repository contains scripts and data for analyzing LinkedIn job postings in India.

Files:
- `Data_.py` — Loads `linkedin_jobs_analysis.csv`, creates visualizations, and saves plots to `result/`.
- `linkedin_jobs_analysis.csv` — Dataset of job postings.
- `result/` — Contains generated plots (`top_locations.png`, `top_skills.png`).

How to run:

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install pandas matplotlib seaborn
```

2. Run the script:

```bash
python Data_.py
```

The generated plots will be saved to `result/`.
