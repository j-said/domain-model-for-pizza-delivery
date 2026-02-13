from abc import ABC, abstractmethod

from .ingredients import PizzaType, DoughType, SauceType, ToppingType
from .pizza import Pizza


class PizzaStore(ABC):

    def order_pizza(self, pizza_type: PizzaType):
        pizza = self.create_pizza(pizza_type)

        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()

        return pizza

    @abstractmethod
    def create_pizza(self, pizza_type: PizzaType) -> Pizza:
        pass


class LvivPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type: PizzaType) -> Pizza:
        match pizza_type:
            case PizzaType.CHEESE:
                return Pizza(
                    name="Lviv Style 'Four Cheeses'",
                    dough=DoughType.THICK,
                    sauce=SauceType.CREAMY_GARLIC,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.PARMESAN,
                        ToppingType.DORBLU,
                        ToppingType.CHEDDAR,
                    ],
                )
            case PizzaType.PEPPERONI:
                return Pizza(
                    name="Lviv Pepperoni & Mushroom",
                    dough=DoughType.THICK,
                    sauce=SauceType.MARINARA,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.PEPPERONI,
                        ToppingType.MUSHROOMS,
                    ],
                )
            case PizzaType.VEGGIE:
                return Pizza(
                    name="Lviv 'Forest' Veggie",
                    dough=DoughType.THICK,
                    sauce=SauceType.PESTO,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.MUSHROOMS,
                        ToppingType.OLIVES,
                        ToppingType.TOMATOES,
                    ],
                )
            case PizzaType.CLAM:
                return Pizza(
                    name="Lviv Creamy Seafood",
                    dough=DoughType.THICK,
                    sauce=SauceType.ALFREDO,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.CLAMS,
                        ToppingType.PARMESAN,
                    ],
                )
            case _:
                raise ValueError(f"Error: {pizza_type} is not defined for Lviv.")


class KyivPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type: PizzaType) -> Pizza:
        match pizza_type:
            case PizzaType.CHEESE:
                return Pizza(
                    name="Kyiv Classic Cheese",
                    dough=DoughType.THIN,
                    sauce=SauceType.MARINARA,
                    toppings=[ToppingType.MOZZARELLA, ToppingType.FETA],
                )
            case PizzaType.PEPPERONI:
                return Pizza(
                    name="Kyiv Traditional Pepperoni",
                    dough=DoughType.THIN,
                    sauce=SauceType.MARINARA,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.PEPPERONI,
                        ToppingType.BASIL,
                    ],
                )
            case PizzaType.VEGGIE:
                return Pizza(
                    name="Kyiv Fitness Veggie",
                    dough=DoughType.THIN,
                    sauce=SauceType.PESTO,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.PEPPERS,
                        ToppingType.SPINACH,
                        ToppingType.ONION,
                    ],
                )
            case PizzaType.CLAM:
                return Pizza(
                    name="Kyiv Mediterranean Clam",
                    dough=DoughType.THIN,
                    sauce=SauceType.CREAMY_GARLIC,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.CLAMS,
                        ToppingType.SHRIMP,
                    ],
                )
            case _:
                raise ValueError(f"Error: {pizza_type} is not defined for Kyiv.")


class DniproPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type: PizzaType) -> Pizza:
        match pizza_type:
            case PizzaType.CHEESE:
                return Pizza(
                    name="Dnipro 'Cheese Bomb'",
                    dough=DoughType.STUFFED,
                    sauce=SauceType.BBQ,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.CHEDDAR,
                        ToppingType.BACON,
                    ],
                )
            case PizzaType.PEPPERONI:
                return Pizza(
                    name="Dnipro Spicy Pepperoni",
                    dough=DoughType.CORNMEAL,
                    sauce=SauceType.SPICY,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.PEPPERONI,
                        ToppingType.SAUSAGE,
                        ToppingType.ONION,
                    ],
                )
            case PizzaType.VEGGIE:
                return Pizza(
                    name="Dnipro Hearty Veggie",
                    dough=DoughType.THICK,
                    sauce=SauceType.MARINARA,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.CORN,
                        ToppingType.PEPPERS,
                        ToppingType.PINEAPPLE,
                    ],
                )
            case PizzaType.CLAM:
                return Pizza(
                    name="Dnipro Port Style",
                    dough=DoughType.THICK,
                    sauce=SauceType.SPICY,
                    toppings=[
                        ToppingType.MOZZARELLA,
                        ToppingType.CLAMS,
                        ToppingType.CALAMARI,
                        ToppingType.PEPPERS,
                    ],
                )
            case _:
                raise ValueError(f"Error: {pizza_type} is not defined for Dnipro.")
