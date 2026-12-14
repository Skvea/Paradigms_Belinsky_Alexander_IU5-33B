# tests/test_bdd_order.py
from unittest.mock import MagicMock
import pytest
from pytest_bdd import given, parsers, scenario, then, when
from src.order_service import OrderService, PaymentGatewayClient
from src.patterns import PromoDiscountPricing


@scenario("features/order.feature", "Заказ латте с овсяным молоком по промокоду")
def test_order_with_promo():
    pass


@pytest.fixture
def context():
    return {}


@given(parsers.parse('клиент с идентификатором "{customer_id}" и шлюз оплаты готовы'))
def setup_client_and_gateway(context, customer_id):
    gateway = MagicMock(spec=PaymentGatewayClient)
    gateway.charge.return_value = "txn_bdd_001"
    context["customer_id"] = customer_id
    context["gateway"] = gateway


@when(
    parsers.parse(
        'клиент заказывает напиток "{kind}" с добавками "{addons}" и скидкой {discount} процентов'
    ),
    converters={"discount": float},
)
def place_order_step(context, kind, addons, discount):
    # Латте (240) + овсяное молоко (50) = 290; скидка 15% -> 246.5
    addon_list = [a.strip() for a in addons.split(",") if a.strip()]
    service = OrderService(
        payment_gateway=context["gateway"],
        pricing_strategy=PromoDiscountPricing(discount),
    )
    context["order"] = service.place_order(
        customer_id=context["customer_id"],
        kind=kind,
        addons=addon_list,
    )


@then(parsers.parse("итоговая сумма заказа составляет {expected_total:f} рублей"))
def check_total(context, expected_total):
    assert context["order"]["total"] == pytest.approx(expected_total)


@then(parsers.parse('платёжный шлюз списывает {amount:f} рублей для клиента "{customer_id}"'))
def check_gateway_charge(context, amount, customer_id):
    args, kwargs = context["gateway"].charge.call_args
    assert kwargs["customer_id"] == customer_id
    assert kwargs["amount"] == pytest.approx(amount)
