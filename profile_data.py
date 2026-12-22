"""Parsing and checking of wind profile measurements."""

import pandas as pd

HEIGHT = "Height"
SPEED = "Wind Speed"


def _numbers(text: str) -> list[float]:
    try:
        return [float(part) for part in text.split(",") if part.strip()]
    except ValueError:
        raise ValueError("Enter comma-separated numbers only.") from None


def _clean(data: pd.DataFrame) -> pd.DataFrame:
    data = data.apply(pd.to_numeric, errors="coerce").dropna()
    if data.empty:
        raise ValueError("No numeric measurements found.")
    if (data < 0).any().any():
        raise ValueError("Heights and wind speeds cannot be negative.")
    return data.sort_values(HEIGHT, ignore_index=True)


def from_text(heights: str, speeds: str) -> pd.DataFrame:
    height_values, speed_values = _numbers(heights), _numbers(speeds)
    if len(height_values) != len(speed_values):
        raise ValueError(
            f"Got {len(height_values)} heights and {len(speed_values)} wind speeds. "
            "The numbers must match."
        )
    return _clean(pd.DataFrame({HEIGHT: height_values, SPEED: speed_values}))


def from_csv(file) -> pd.DataFrame:
    data = pd.read_csv(file)
    data.columns = data.columns.str.strip().str.lower()
    if not {"height", "wind speed"} <= set(data.columns):
        raise ValueError(
            "The CSV needs 'Height' and 'Wind Speed' columns. "
            f"Found: {', '.join(data.columns)}"
        )
    data = data[["height", "wind speed"]].set_axis([HEIGHT, SPEED], axis=1)
    return _clean(data)
