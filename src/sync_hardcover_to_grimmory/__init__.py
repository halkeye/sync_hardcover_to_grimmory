import argparse
import logging
import os

import requests

from .cli import Cli

logger = logging.getLogger(__name__)


def setup_logging(level: str = "info") -> None:
    """Configure root logger and suppress noisy third-party loggers.

    Args:
        level: Logging level as a string (e.g., "debug", "info", "warning").
    """
    logging.basicConfig(
        level=level.upper(),
        format="[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
        handlers=[logging.FileHandler("pysub.log"), logging.StreamHandler()],
    )


def main() -> None:
    return Cli().main()


if __name__ == "__main__":
    Cli().main()
