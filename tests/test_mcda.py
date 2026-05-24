"""Tests for MCDA functions."""

import numpy as np
import pandas as pd

from esg_mcda_insights.mcda import (
    calculate_weighted_esg_score,
    min_max_normalise,
    topsis_rank,
)


def test_min_max_normalise_benefit():
    series = pd.Series([10, 20, 30])
    result = min_max_normalise(series, benefit=True)
    assert result.tolist() == [0.0, 0.5, 1.0]


def test_min_max_normalise_cost():
    series = pd.Series([10, 20, 30])
    result = min_max_normalise(series, benefit=False)
    assert result.tolist() == [1.0, 0.5, 0.0]


def test_weighted_esg_score():
    df = pd.DataFrame(
        {
            "environmental_score": [80],
            "social_score": [70],
            "governance_score": [90],
        }
    )

    result = calculate_weighted_esg_score(df)
    assert np.isclose(result.loc[0, "weighted_esg_score"], 80.0)


def test_topsis_rank_returns_best_company_first():
    df = pd.DataFrame(
        {
            "company": ["A", "B"],
            "sector": ["Energy", "Energy"],
            "environmental_score": [90, 40],
            "social_score": [85, 50],
            "governance_score": [88, 45],
            "revenue_growth": [0.12, 0.03],
            "profit_margin": [0.20, 0.05],
            "carbon_intensity": [100, 500],
            "controversy_risk": [2, 8],
        }
    )

    result = topsis_rank(df)
    assert result.iloc[0]["company"] == "A"
    assert result.iloc[0]["rank"] == 1
