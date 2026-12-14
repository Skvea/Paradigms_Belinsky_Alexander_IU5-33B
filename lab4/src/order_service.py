from typing import Iterable, Optional
from src.patterns import (
    Beverage,
    BeverageFactory,
    CaramelSyrupDecorator,
    OatMilkDecorator,
    PricingStrategy,
    StandardPricing,
)


class PaymentGatewayClient:
    """Внешний шлюз оплаты (в тестах подменяется Mock-объектом)."""

    def charge(self, customer_id: str, amount: float, description: str) -> str:
        raise NotImplementedError("Реальный вызов внешнего платёжного API")


class OrderService:
    _addons = {
        "oat_milk": OatMilkDecorator,
        "caramel": CaramelSyrupDecorator,
    }

    def __init__(
        self,
        payment_gateway: PaymentGatewayClient,
        pricing_strategy: Optional[PricingStrategy] = None,
    ) -> None:
        self.payment_gateway = payment_gateway
        self.pricing_strategy = pricing_strategy or StandardPricing()

    def build_beverage(self, kind: str, addons: Iterable[str] = ()) -> Beverage:
        beverage = BeverageFactory.create_beverage(kind)
        for addon in addons:
            key = addon.strip().lower()
            if key not in self._addons:
                raise ValueError(f"Неизвестная добавка: {addon}")
            beverage = self._addons[key](beverage)
        return beverage

    def place_order(
        self,
        customer_id: str,
        kind: str,
        addons: Iterable[str] = (),
        strategy: Optional[PricingStrategy] = None,
    ) -> dict:
        beverage = self.build_beverage(kind, addons)
        active_strategy = strategy or self.pricing_strategy
        total = active_strategy.calculate_total(beverage.cost())
        description = beverage.get_description()

        transaction_id = self.payment_gateway.charge(
            customer_id=customer_id,
            amount=total,
            description=description,
        )
        return {
            "customer_id": customer_id,
            "description": description,
            "total": total,
            "transaction_id": transaction_id,
        }
