"""Thin command-line entry point."""

import argparse
from collections.abc import Sequence

from {{ cookiecutter.package_name }}.pipeline import SAMPLE_VALUES, summarize


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface.

    Args:
        argv: Arguments without the program name. Defaults to ``sys.argv[1:]``.

    Returns:
        The process exit code.
    """
    parser = argparse.ArgumentParser(
        prog="{{ cookiecutter.cli_name }}",
        description=__doc__,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="run the pipeline on built-in sample data and exit",
    )
    args = parser.parse_args(argv)

    if not args.check:
        parser.print_help()
        return 0

    print(f"ok: {summarize(SAMPLE_VALUES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
