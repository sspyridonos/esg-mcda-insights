"""Command line interface for ESG MCDA Insights."""

import argparse
from pathlib import Path

from .data_loader import load_dataset
from .mcda import run_full_analysis
from .reporting import save_outputs
from .visualization import create_all_visualisations


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""

    parser = argparse.ArgumentParser(
        description="Run ESG scoring, TOPSIS ranking and visual reporting."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to the input CSV file.",
    )

    parser.add_argument(
        "--output",
        default="outputs",
        help="Directory where output files will be saved.",
    )

    return parser.parse_args()


def main() -> None:
    """Run the ESG MCDA workflow."""

    args = parse_args()
    output_dir = Path(args.output)

    df = load_dataset(args.input)
    ranked_df = run_full_analysis(df)

    save_outputs(ranked_df, output_dir)
    create_all_visualisations(ranked_df, output_dir)

    best_company = ranked_df.iloc[0]["company"]
    best_score = ranked_df.iloc[0]["topsis_score"]

    print("Analysis completed successfully.")
    print(f"Best-ranked company: {best_company} with TOPSIS score {best_score:.3f}")
    print(f"Outputs saved to: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
