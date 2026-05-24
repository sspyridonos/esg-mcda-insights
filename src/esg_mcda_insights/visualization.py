"""Visualisation utilities for ESG MCDA analysis."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .reporting import create_sector_summary


def plot_top_companies(df: pd.DataFrame, output_dir: str | Path, top_n: int = 10) -> None:
    """Create a bar chart of the top-ranked companies."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    top = df.sort_values("topsis_score", ascending=False).head(top_n)

    plt.figure(figsize=(10, 6))
    plt.barh(top["company"], top["topsis_score"])
    plt.gca().invert_yaxis()
    plt.xlabel("TOPSIS score")
    plt.ylabel("Company")
    plt.title(f"Top {top_n} companies by ESG MCDA score")
    plt.tight_layout()
    plt.savefig(output_dir / "top_companies_bar_chart.png", dpi=160)
    plt.close()


def plot_sector_esg_profile(df: pd.DataFrame, output_dir: str | Path) -> None:
    """Create a sector-level ESG profile chart."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    sector_summary = create_sector_summary(df)

    plt.figure(figsize=(10, 6))
    plt.bar(sector_summary["sector"], sector_summary["average_esg_score"])
    plt.xticks(rotation=35, ha="right")
    plt.ylabel("Average weighted ESG score")
    plt.title("Average ESG score by sector")
    plt.tight_layout()
    plt.savefig(output_dir / "sector_esg_profile.png", dpi=160)
    plt.close()


def plot_risk_return_esg_scatter(df: pd.DataFrame, output_dir: str | Path) -> None:
    """Create a scatter plot combining profitability, risk and ESG performance."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 6))
    scatter = plt.scatter(
        df["profit_margin"],
        df["controversy_risk"],
        s=df["weighted_esg_score"] * 2,
        alpha=0.65,
    )
    plt.xlabel("Profit margin")
    plt.ylabel("Controversy risk")
    plt.title("Profitability, controversy risk and ESG performance")
    plt.tight_layout()
    plt.savefig(output_dir / "risk_return_esg_scatter.png", dpi=160)
    plt.close()


def create_all_visualisations(df: pd.DataFrame, output_dir: str | Path) -> None:
    """Create all standard visual outputs."""

    plot_top_companies(df, output_dir)
    plot_sector_esg_profile(df, output_dir)
    plot_risk_return_esg_scatter(df, output_dir)
