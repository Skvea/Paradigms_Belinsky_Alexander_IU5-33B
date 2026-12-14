import pytest
from src.patterns import (
    BeverageFactory,
    CaramelSyrupDecorator,
    Espresso,
    Latte,
    OatMilkDecorator,
    PromoDiscountPricing,
    StandardPricing,
    VipPricing,
)


def test_factory_creates_expected_beverages():
    assert isinstance(BeverageFactory.create_beverage("espresso"), Espresso)
    assert isinstance(BeverageFactory.create_beverage("LATTE"), Latte)


def test_factory_raises_on_unknown_beverage():
    with pytest.raises(ValueError, match="Неизвестный тип напитка"):
        BeverageFactory.create_beverage("raf")


def test_decorators_stack_description_and_cost():
    drink = BeverageFactory.create_beverage("latte")  # 240.0
    drink = OatMilkDecorator(drink)                   # +50.0 -> 290.0
    drink = CaramelSyrupDecorator(drink)              # +40.0 -> 330.0

    assert drink.get_description() == "Латте + овсяное молоко + карамельный сироп"
    assert drink.cost() == 330.0


@pytest.mark.parametrize(
    "strategy,base_cost,expected",
    [
        (StandardPricing(), 330.0, 330.0),
        (PromoDiscountPricing(15.0), 200.0, 170.0),
        (VipPricing(20.0, fixed_bonus=10.0), 200.0, 150.0),
    ],
)
def test_pricing_strategies(strategy, base_cost, expected):
    assert strategy.calculate_total(base_cost) == expected
