import argparse
import logging

import matplotlib.pyplot as plt

from src.data_utils import TRIMMED_PERCENTILE_FNAME, load_json

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def plot_level_distribution(
    data_file: str = TRIMMED_PERCENTILE_FNAME,
    output_file: str = "level_distribution.png",
    max_level: int = 3000,
) -> None:
    """Plot the Steam player level distribution from cached percentile data.

    Args:
        data_file: Path to the JSON file with level-to-percentile data.
        output_file: Path to save the plot image.
        max_level: Maximum level to include in the plot.
    """
    d = load_json(data_file)

    levels = sorted((int(k) for k in d.keys() if int(k) <= max_level))
    percentiles = [d[str(level)] for level in levels]

    if not levels:
        logger.error("No data found in %s", data_file)
        return

    plt.figure(figsize=(12, 6))
    plt.plot(levels, percentiles, linewidth=1.5, color="steelblue")
    plt.xlabel("Steam Player Level")
    plt.ylabel("Percentile (%)")
    plt.title("Steam Player Level Distribution")
    plt.grid(True, alpha=0.3)
    plt.xlim(0, max_level)
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    logger.info("Plot saved to %s", output_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plot Steam player level distribution.")
    parser.add_argument(
        "--data-file",
        type=str,
        default=TRIMMED_PERCENTILE_FNAME,
        help="Path to the JSON data file",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="level_distribution.png",
        help="Output image file path",
    )
    parser.add_argument(
        "--max-level",
        type=int,
        default=3000,
        help="Maximum level to display",
    )
    args = parser.parse_args()
    plot_level_distribution(
        data_file=args.data_file,
        output_file=args.output,
        max_level=args.max_level,
    )
