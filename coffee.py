from typing import Tuple, List, Optional

class CoffeeOrder:
    BASE_PRICES = {
        "espresso": 200.0,
        "americano": 250.0,
        "latte": 300.0,
        "cappuccino": 320.0,
    }

    SIZE_MULTIPLIERS = {
        "small": 1.0,
        "medium": 1.2,
        "large": 1.4,
    }

    MILK_SURCHARGE = {
        "none": 0.0,
        "whole": 30.0,
        "skim": 30.0,
        "oat": 60.0,
        "soy": 50.0,
    }

    SYRUP_SURCHARGE = 40.0
    ICE_SURCHARGE = 0.2

    MAX_SUGAR = 5
    MAX_SYRUPS = 4

    def __init__(
        self,
        base: str,
        size: str,
        milk: str = "none",
        syrups: Optional[List[str]] = None,
        sugar: int = 0,
        iced: bool = False,
    ) -> None:
        if not base or base not in self.BASE_PRICES:
            raise ValueError(f"Недопустимая основа: {base}")
        if not size or size not in self.SIZE_MULTIPLIERS:
            raise ValueError(f"Недопустимый размер: {size}")

        self._base = base
        self._size = size
        self._milk = milk if milk in self.MILK_SURCHARGE else "none"
        self._syrups: Tuple[str, ...] = tuple(syrups) if syrups else ()
        self._sugar = sugar
        self._iced = iced

        if not 0 <= self._sugar <= self.MAX_SUGAR:
            raise ValueError(f"Количество сахара должно быть от 0 до {self.MAX_SUGAR}")
        if len(self._syrups) > self.MAX_SYRUPS:
            raise ValueError(f"Максимальное количество сиропов: {self.MAX_SYRUPS}")

        self._price = self._calculate_price()
        self._description = self._build_description()

    def _calculate_price(self) -> float:
        base_price = self.BASE_PRICES[self._base]
        size_multiplier = self.SIZE_MULTIPLIERS[self._size]

        price = base_price * size_multiplier
        price += self.MILK_SURCHARGE[self._milk]
        price += len(self._syrups) * self.SYRUP_SURCHARGE

        if self._iced:
            price += self.ICE_SURCHARGE

        return round(price, 2)

    def _build_description(self) -> str:
        parts = [f"{self._size} {self._base}"]

        if self._milk != "none":
            parts.append(f"with {self._milk} milk")

        if self._syrups:
            syrups_str = ", ".join(self._syrups)
            parts.append(f"+{syrups_str}")

        if self._iced:
            parts.append("(iced)")

        if self._sugar > 0:
            parts.append(f"{self._sugar} tsp sugar")

        return " ".join(parts)

    @property
    def base(self) -> str:
        return self._base

    @property
    def size(self) -> str:
        return self._size

    @property
    def milk(self) -> str:
        return self._milk

    @property
    def syrups(self) -> Tuple[str, ...]:
        return self._syrups

    @property
    def sugar(self) -> int:
        return self._sugar

    @property
    def iced(self) -> bool:
        return self._iced

    @property
    def price(self) -> float:
        return self._price

    @property
    def description(self) -> str:
        return self._description

    def __str__(self) -> str:
        if self._description:
            return self._description
        return f"Coffee order: {self._price} RUB"


if __name__ == "__main__":
    print("Создаём базовый заказ...")
    order = CoffeeOrder(
        base="latte",
        size="medium",
        milk="oat",
        syrups=["vanilla", "caramel"],
        sugar=2,
        iced=True,
    )

    assert isinstance(order.base, str) and order.base
    assert isinstance(order.size, str) and order.size
    assert isinstance(order.milk, str)
    assert isinstance(order.syrups, tuple)
    assert isinstance(order.sugar, int)
    assert isinstance(order.iced, bool)
    assert isinstance(order.price, float) and order.price > 0
    assert isinstance(order.description, str) and order.description

    assert order.milk == "oat"
    assert set(order.syrups) == {"vanilla", "caramel"}
    assert order.sugar == 2
    assert order.iced is True

    print("Описание заказа:", order)
    print("Цена заказа:", order.price, "RUB")

    try:
        bad_order = CoffeeOrder(base="mocha", size="small")
    except ValueError as e:
        print("Ожидаемая ошибка при неверной основе:", e)

    try:
        bad_order = CoffeeOrder(base="espresso", size="small", sugar=10)
    except ValueError as e:
        print("Ожидаемая ошибка при превышении сахара:", e)

    print("Все проверки пройдены.")