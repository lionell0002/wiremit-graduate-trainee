from decimal import Decimal
import pytest 

from app.fee import calculate_fee

#combines the different parameters which are to be tested
@pytest.mark.parametrize('amount, expected_fee', [
    (10, Decimal("2.00")),
    (50, Decimal("2.00")),
    (66.67, Decimal("2.00")),
    (100, Decimal("3.00")),
    (1000, Decimal("30.00")),
])
#the actual test function
def test_calculate_fee(amount, expected_fee):
    result = calculate_fee(amount)

    assert result == expected_fee