from app import CalculationRequest, calculate, health


def test_health():
    assert health() == {"status": "ok"}


def test_calculate_endpoint_logic():
    response = calculate(
        CalculationRequest(
            operation="multiply",
            a=6,
            b=7,
        )
    )
    assert response.result == 42
