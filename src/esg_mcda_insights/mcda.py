"""Core ESG scoring and MCDA methods."""

import numpy as np
import pandas as pd

from .config import Criterion, ESG_PILLAR_WEIGHTS, TOPSIS_CRITERIA


def min_max_normalise(series: pd.Series, *, benefit: bool = True) -> pd.Series:
    """Normalise a numeric series to the 0-1 range.

    Args:
        series: Numeric pandas Series.
        benefit: If True, higher values are better. If False, lower values are better.

    Returns:
        Normalised pandas Series.
    """

    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series(np.ones(len(series)), index=series.index)

    if benefit:
        return (series - minimum) / (maximum - minimum)

    return (maximum - series) / (maximum - minimum)


def calculate_weighted_esg_score(
    df: pd.DataFrame,
    weights: dict[str, float] | None = None,
) -> pd.DataFrame:
    """Calculate a weighted ESG score from environmental, social and governance pillars."""

    weights = weights or ESG_PILLAR_WEIGHTS
    result = df.copy()

    total_weight = sum(weights.values())
    if not np.isclose(total_weight, 1.0):
        raise ValueError(f"ESG pillar weights must sum to 1. Current sum: {total_weight}")

    result["weighted_esg_score"] = sum(
        result[column] * weight for column, weight in weights.items()
    )

    return result


def topsis_rank(
    df: pd.DataFrame,
    criteria: list[Criterion] | None = None,
) -> pd.DataFrame:
    """Apply the TOPSIS method to rank alternatives.

    Args:
        df: Input DataFrame.
        criteria: List of Criterion objects.

    Returns:
        DataFrame with TOPSIS score and rank.
    """

    criteria = criteria or TOPSIS_CRITERIA
    result = df.copy()

    criterion_names = [criterion.name for criterion in criteria]
    missing = set(criterion_names).difference(result.columns)
    if missing:
        raise ValueError(f"Missing TOPSIS criteria columns: {sorted(missing)}")

    weights = np.array([criterion.weight for criterion in criteria], dtype=float)
    if not np.isclose(weights.sum(), 1.0):
        raise ValueError(f"TOPSIS criterion weights must sum to 1. Current sum: {weights.sum()}")

    matrix = result[criterion_names].astype(float).to_numpy()

    denominator = np.sqrt((matrix ** 2).sum(axis=0))
    denominator[denominator == 0] = 1

    normalised = matrix / denominator
    weighted = normalised * weights

    ideal = np.zeros(len(criteria))
    anti_ideal = np.zeros(len(criteria))

    for idx, criterion in enumerate(criteria):
        if criterion.kind == "benefit":
            ideal[idx] = weighted[:, idx].max()
            anti_ideal[idx] = weighted[:, idx].min()
        elif criterion.kind == "cost":
            ideal[idx] = weighted[:, idx].min()
            anti_ideal[idx] = weighted[:, idx].max()
        else:
            raise ValueError(f"Criterion kind must be 'benefit' or 'cost': {criterion}")

    distance_to_ideal = np.sqrt(((weighted - ideal) ** 2).sum(axis=1))
    distance_to_anti_ideal = np.sqrt(((weighted - anti_ideal) ** 2).sum(axis=1))

    score = distance_to_anti_ideal / (distance_to_ideal + distance_to_anti_ideal)

    result["topsis_score"] = score
    result["rank"] = result["topsis_score"].rank(ascending=False, method="dense").astype(int)

    return result.sort_values(["rank", "company"]).reset_index(drop=True)


def run_full_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Run weighted ESG scoring and TOPSIS ranking."""

    scored = calculate_weighted_esg_score(df)
    ranked = topsis_rank(scored)
    return ranked
