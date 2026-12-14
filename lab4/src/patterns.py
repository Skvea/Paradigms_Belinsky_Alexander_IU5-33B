from abc import ABC, abstractmethod


# --- 1. Базовый компонент и конкретные напитки ---
class Beverage(ABC):
    @abstractmethod
    def get_description(self) -> str:
        pass

    @abstractmethod
    def cost(self) -> float:
        pass


class Espresso(Beverage):
    def get_description(self) -> str:
        return "Эспрессо"

    def cost(self) -> float:
        return 180.0


class Latte(Beverage):
    def get_description(self) -> str:
        return "Латте"

    def cost(self) -> float:
        return 240.0


class Matcha(Beverage):
    def get_description(self) -> str:
        return "Матча"

    def cost(self) -> float:
        return 260.0


# --- 2. Порождающий шаблон: Factory Method ---
class BeverageFactory:
    _registry = {
        "espresso": Espresso,
        "latte": Latte,
        "matcha": Matcha,
    }

    @classmethod
    def create_beverage(cls, kind: str) -> Beverage:
        key = kind.strip().lower()
        if key not in cls._registry:
            raise ValueError(f"Неизвестный тип напитка: {kind}")
        return cls._registry[key]()


# --- 3. Структурный шаблон: Decorator ---
class BeverageDecorator(Beverage):
    def __init__(self, beverage: Beverage) -> None:
        self._beverage = beverage

    def get_description(self) -> str:
        return self._beverage.get_description()

    def cost(self) -> float:
        return self._beverage.cost()


class OatMilkDecorator(BeverageDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()} + овсяное молоко"

    def cost(self) -> float:
        return round(self._beverage.cost() + 50.0, 2)


class CaramelSyrupDecorator(BeverageDecorator):
    def get_description(self) -> str:
        return f"{self._beverage.get_description()} + карамельный сироп"

    def cost(self) -> float:
        return round(self._beverage.cost() + 40.0, 2)


# --- 4. Поведенческий шаблон: Strategy ---
class PricingStrategy(ABC):
    @abstractmethod
    def calculate_total(self, base_cost: float) -> float:
        pass


class StandardPricing(PricingStrategy):
    def calculate_total(self, base_cost: float) -> float:
        return round(base_cost, 2)


class PromoDiscountPricing(PricingStrategy):
    def __init__(self, discount_percent: float = 15.0) -> None:
        if not 0 <= discount_percent <= 100:
            raise ValueError("Скидка должна быть в диапазоне от 0 до 100%")
        self.discount_percent = discount_percent

    def calculate_total(self, base_cost: float) -> float:
        discounted = base_cost * (1 - self.discount_percent / 100.0)
        return round(discounted, 2)


class VipPricing(PricingStrategy):
    def __init__(self, discount_percent: float = 20.0, fixed_bonus: float = 0.0) -> None:
        self.discount_percent = discount_percent
        self.fixed_bonus = fixed_bonus

    def calculate_total(self, base_cost: float) -> float:
        total = base_cost * (1 - self.discount_percent / 100.0) - self.fixed_bonus
        return round(max(0.0, total), 2)
