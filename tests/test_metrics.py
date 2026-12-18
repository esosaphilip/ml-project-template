import pytest

from src.metrics import cancelled_rate


@pytest.mark.parametrize("total", [0, -5])
def test_cancelled_rate_edgecases(total):

    with pytest.raises(ValueError) as error:
        cancelled_rate(25, total)

    assert str(error.value) == "total must be greater than 0"


def test_cancelled_rate():

    result = cancelled_rate(25, 100)

    assert result == 0.25


def test_cancelled_rate_negative_cancelled():

    with pytest.raises(ValueError) as error:
        cancelled_rate(-5, 100)

    assert str(error.value) == "cancelled cannot be negative"


@pytest.mark.parametrize("cancelled, total", [(150, 100)])
def test_cancelled_rate_canclled_greater_total(cancelled, total):

    with pytest.raises(ValueError) as error:
        cancelled_rate(cancelled, total)

    assert str(error.value) == "cancelled cannot greater than  total"
