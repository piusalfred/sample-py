"""Domain logic shared by the CLI, the notebooks and the tests."""

from collections.abc import Sequence
from dataclasses import dataclass
from statistics import fmean

SAMPLE_VALUES: tuple[float, ...] = (3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0)


@dataclass(frozen=True, slots=True)
class Summary:
    """Descriptive statistics for a series of numbers."""

    count: int
    minimum: float
    maximum: float
    mean: float


def summarize(values: Sequence[float]) -> Summary:
    """Summarize a series of numbers.

    Args:
        values: The numbers to summarize.

    Returns:
        The count, minimum, maximum and mean of ``values``.

    Raises:
        ValueError: If ``values`` is empty.
    """
    if not values:
        msg = "values must not be empty"
        raise ValueError(msg)
    return Summary(
        count=len(values),
        minimum=min(values),
        maximum=max(values),
        mean=fmean(values),
    )
