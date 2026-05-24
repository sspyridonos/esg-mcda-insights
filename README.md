# ESG MCDA Insights

A professional Python mini-project for **data management, analysis, and visualisation** of ESG performance using a transparent Multi-Criteria Decision Analysis workflow.

## What this project does

`ESG MCDA Insights` takes a dataset of organisations, sectors, ESG indicators and financial metrics, then:

1. Validates the input data
2. Normalises ESG criteria
3. Calculates weighted ESG pillar scores
4. Applies the TOPSIS multi-criteria ranking method
5. Produces clean ranking outputs
6. Creates publication-ready visualisations
7. Runs from the command line
8. Includes tests for the core analytical logic

## Why this is useful

ESG data are often multidimensional, inconsistent and difficult to compare. This project demonstrates how Python can support transparent decision-making by combining:

- Data quality checks
- Reproducible analysis
- Weighted scoring
- Multi-criteria decision analysis
- Visual communication of results

## Project structure

```text
esg_mcda_insights/
├── data/
│   └── sample_esg_companies.csv
├── outputs/
├── src/
│   └── esg_mcda_insights/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── data_loader.py
│       ├── mcda.py
│       ├── reporting.py
│       └── visualization.py
├── tests/
│   └── test_mcda.py
├── pyproject.toml
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/your-username/esg-mcda-insights.git
cd esg-mcda-insights
pip install -r requirements.txt
```

## Run the analysis

```bash
python -m esg_mcda_insights.cli \
  --input data/sample_esg_companies.csv \
  --output outputs
```

After running, the `outputs/` folder will contain:

```text
ranked_companies.csv
sector_summary.csv
top_companies_bar_chart.png
sector_esg_profile.png
risk_return_esg_scatter.png
```

## Example input columns

The default sample dataset uses the following structure:

```text
company,sector,environmental_score,social_score,governance_score,
carbon_intensity,controversy_risk,revenue_growth,profit_margin
```

Higher values are better for:

- environmental_score
- social_score
- governance_score
- revenue_growth
- profit_margin

Lower values are better for:

- carbon_intensity
- controversy_risk

## Methodology

### Weighted ESG score

The ESG score is calculated as a weighted aggregation of the three ESG pillars:

```text
ESG score = 0.40 × Environmental + 0.30 × Social + 0.30 × Governance
```

The default weights can be changed in `config.py`.

### TOPSIS ranking

The TOPSIS method ranks alternatives according to their distance from an ideal and anti-ideal solution.

This is useful when evaluating companies across multiple benefit and cost criteria.

The default criteria are:

| Criterion | Type |
|---|---|
| environmental_score | Benefit |
| social_score | Benefit |
| governance_score | Benefit |
| revenue_growth | Benefit |
| profit_margin | Benefit |
| carbon_intensity | Cost |
| controversy_risk | Cost |

## Testing

Run tests with:

```bash
pytest
```

## Skills demonstrated

This repository demonstrates:

- Python package organisation
- Pandas data processing
- NumPy-based analytical modelling
- ESG analytics
- MCDA / TOPSIS implementation
- Matplotlib visualisation
- CLI design
- Automated tests
- Clean documentation
- Reproducible project structure


