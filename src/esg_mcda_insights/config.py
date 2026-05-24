"""Configuration for ESG MCDA analysis."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Criterion:
    """A decision criterion used in MCDA analysis.

    Attributes:
        name: Column name in the input dataset.
        weight: Relative importance of the criterion.
        kind: Either "benefit" if higher values are preferred or "cost" if lower values are preferred.
    """

    name: str
    weight: float
    kind: str


ESG_PILLAR_WEIGHTS = {
    "environmental_score": 0.40,
    "social_score": 0.30,
    "governance_score": 0.30,
}


TOPSIS_CRITERIA = [
    Criterion("environmental_score", 0.20, "benefit"),
    Criterion("social_score", 0.15, "benefit"),
    Criterion("governance_score", 0.15, "benefit"),
    Criterion("revenue_growth", 0.15, "benefit"),
    Criterion("profit_margin", 0.15, "benefit"),
    Criterion("carbon_intensity", 0.10, "cost"),
    Criterion("controversy_risk", 0.10, "cost"),
]
