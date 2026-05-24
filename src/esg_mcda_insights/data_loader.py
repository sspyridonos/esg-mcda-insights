"""Data loading and validation utilities."""

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "company",
    "sector",
    "environmental_score",
    "social_score",
    "governance_score",
    "carbon_intensity",
    "controversy_risk",
    "revenue_growth",
    "profit_margin",
}


NUMERIC_COLUMNS = [
    "environmental_score",
    "social_score",
    "governance_score",
    "carbon_intensity",
    "controversy_risk",
    "revenue_growth",
    "profit_margin",
]


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load a CSV dataset and validate its structure.

    Args:
        path: Path to the CSV file.

    Returns:
        A validated pandas DataFrame.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ValueError: If required columns are missing or numeric columns contain invalid values.
    """

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    df = pd.read_csv(path)
    validate_dataset(df)
    return df


def validate_dataset(df: pd.DataFrame) -> None:
    """Validate the structure and quality of an ESG dataset."""

    missing_columns = REQUIRED_COLUMNS.difference(df.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Missing required columns: {missing}")

    if df.empty:
        raise ValueError("The input dataset is empty.")

    duplicate_companies = df["company"].duplicated().sum()
    if duplicate_companies:
        raise ValueError(f"The dataset contains {duplicate_companies} duplicate company names.")

    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        if df[column].isna().any():
            raise ValueError(f"Column '{column}' contains missing or non-numeric values.")

    score_columns = ["environmental_score", "social_score", "governance_score"]
    for column in score_columns:
        invalid = ~df[column].between(0, 100)
        if invalid.any():
            raise ValueError(f"Column '{column}' must contain values between 0 and 100.")
