from random import randint

from .ingredients import DoughType, SauceType, ToppingType


class Pizza:
    def __init__(
        self, name: str, dough: DoughType, sauce: SauceType, toppings: list[ToppingType]
    ):
        self._name = name
        self._dough = dough
        self._sauce = sauce
        self._toppings = toppings

    @property
    def name(self) -> str:
        return self._name

    @property
    def dough(self) -> DoughType:
        return self._dough

    @property
    def sauce(self) -> SauceType:
        return self._sauce

    @property
    def toppings(self) -> list[ToppingType]:
        return self._toppings.copy()

    def prepare(self):
        print(f"---------- Preparing: {self.name} ----------")
        print(f"1. Tossing dough: {self.dough.value} {randint(1, 99)} times")
        print(f"2. Adding sauce: {self.sauce.value}")
        topping_names = [t.value for t in self.toppings]
        print(f"3. Adding toppings: {', '.join(topping_names)}")
        return

    def bake(self):
        print(
            f"4. Baking {self.name} for {randint(1, 99)} minutes at {randint(-700, 1000)} degrees..."
        )
        return

    def cut(self):
        print(f"5. Cutting {self.name} into diagonal slices {randint(1, 99)} times...")
        return

    def box(self):
        print(f"6. Placing {self.name} in the official PizzaStore box.")
        print("--------------------------------------------------")
        return

    def to_dict(self) -> dict[str, str | list[str]]:
        return {
            "name": self.name,
            "dough": self.dough.value,
            "sauce": self.sauce.value,
            "toppings": [t.value for t in self.toppings],
        }
