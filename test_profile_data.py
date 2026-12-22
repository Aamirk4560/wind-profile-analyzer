import io

import pytest

from profile_data import HEIGHT, SPEED, from_csv, from_text


def test_text_is_sorted_by_height():
    data = from_text("30, 10, 20", "12, 5, 8")
    assert data[HEIGHT].tolist() == [10, 20, 30]
    assert data[SPEED].tolist() == [5, 8, 12]


@pytest.mark.parametrize("heights, speeds", [("1,2", "1"), ("a", "1"), ("", ""), ("1", "-3")])
def test_bad_text(heights, speeds):
    with pytest.raises(ValueError):
        from_text(heights, speeds)


def test_csv_headers_are_normalised_and_bad_rows_dropped():
    data = from_csv(io.StringIO(" HEIGHT ,Wind Speed\n10,5\n20,\n30,12\n"))
    assert data[HEIGHT].tolist() == [10, 30]


def test_csv_without_required_columns():
    with pytest.raises(ValueError, match="Found: a, b"):
        from_csv(io.StringIO("a,b\n1,2\n"))
