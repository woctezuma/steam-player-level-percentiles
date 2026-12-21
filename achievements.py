import argparse
import logging

from src.math_utils import compute_denominators_from_dict
from src.percentage_utils import build_dict_from_achievements
from src.query_utils import query_achievement_percentages

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main(args: argparse.Namespace) -> int:
    """Query achievement unlock percentages and compute the LCM of denominators.

    Args:
        args: Parsed command-line arguments with app_id and min_num_decimals.

    Returns:
        Zero on success, or one if the achievement percentages could not be fetched.
    """
    achievements = query_achievement_percentages(app_id=args.app_id)
    if achievements is None:
        logger.error("Failed to fetch achievement percentages for app %d", args.app_id)
        return 1
    d = build_dict_from_achievements(
        achievements,
        min_num_decimals=args.min_num_decimals,
    )
    n = compute_denominators_from_dict(d, max_input_value=100)

    logger.info("Least Common Multiple: %d", n)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--app-id",
        type=int,
        default=788100,
        help="AppID",
    )
    parser.add_argument(
        "--min-num-decimals",
        type=int,
        default=14,
        help="Percentages with strictly fewer decimals will be skipped",
    )
    arguments = parser.parse_args()
    raise SystemExit(main(arguments))
