"""Reporting helpers for ESG analysis."""

from pathlib import Path

import pandas as pd


def create_sector_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Create a sector-level summary table."""

    summary = (
        df.groupby("sector", as_index=False)
        .agg(
            companies=("company", "count"),
            average_esg_score=("weighted_esg_score", "mean"),
            average_topsis_score=("topsis_score", "mean"),
            average_carbon_intensity=("carbon_intensity", "mean"),
            average_controversy_risk=("controversy_risk", "mean"),
        )
        .sort_values("average_topsis_score", ascending=False)
    )

    numeric_columns = summary.select_dtypes(include="number").columns
    summary[numeric_columns] = summary[numeric_columns].round(3)
    return summary


def save_outputs(ranked_df: pd.DataFrame, output_dir: str | Path) -> None:
    """Save ranked company output and sector summary."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ranked_df.to_csv(output_dir / "ranked_companies.csv", index=False)
    create_sector_summary(ranked_df).to_csv(output_dir / "sector_summary.csv", index=False)
