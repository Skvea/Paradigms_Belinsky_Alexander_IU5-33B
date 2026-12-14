from unittest.mock import MagicMock
from src.order_service import OrderService, PaymentGatewayClient
from src.patterns import PromoDiscountPricing


def test_place_order_calls_payment_gateway_with_discounted_total():
    mock_gateway = MagicMock(spec=PaymentGatewayClient)
    mock_gateway.charge.return_value = "txn_98765"

    service = OrderService(
        payment_gateway=mock_gateway,
        pricing_strategy=PromoDiscountPricing(discount_percent=10.0),
    )

    # Матча (260) + карамель (40) = 300; скидка 10% -> 270.0
    result = service.place_order(
        customer_id="user_42",
        kind="matcha",
        addons=["caramel"],
    )

    mock_gateway.charge.assert_called_once_with(
        customer_id="user_42",
        amount=270.0,
        description="Матча + карамельный сироп",
    )
    assert result["transaction_id"] == "txn_98765"
    assert result["total"] == 270.0
