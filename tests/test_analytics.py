import pytest

from analytics import calculate_base_100, calculate_max_drawdown, calculate_period_return


def make_prices(*closes):
    return [
        {"date": f"2026-01-0{day}", "ticker": "AAPL", "close": close}
        for day, close in enumerate(closes, start=1)
    ]


# Cas nominal
def test_calculate_base_100_returns_expected_values():
    result = calculate_base_100(make_prices(80, 100))
    assert [row["value"] for row in result] == [100.0, 125.0]


# Valeur connue : (110 / 100 - 1) * 100 = 10
def test_calculate_period_return_matches_hand_calculation():
    assert calculate_period_return(make_prices(100, 105, 110)) == pytest.approx(10.0)


# Cas limite : un seul prix
def test_calculate_period_return_single_price_is_zero():
    assert calculate_period_return(make_prices(50)) == 0.0


# Cas d'erreur : liste vide
def test_calculate_base_100_empty_series_raises():
    with pytest.raises(ValueError):
        calculate_base_100([])


# Plus haut a 120, puis baisse a 90 : 90 / 120 - 1 = -25 %
def test_calculate_max_drawdown_matches_hand_calculation():
    assert calculate_max_drawdown(make_prices(100, 120, 90, 110)) == pytest.approx(-25.0)


# Prix de cloture manquant
def test_calculate_period_return_missing_close_raises():
    with pytest.raises(ValueError):
        calculate_period_return(make_prices(100, None))
