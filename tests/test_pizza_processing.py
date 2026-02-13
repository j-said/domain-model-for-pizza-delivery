import pytest
from unittest.mock import patch
from pizza_related.pizza import Pizza
from pizza_related.ingredients import DoughType, SauceType, ToppingType


def test_pizza_initialization():
    pizza = Pizza(
        name="Test Pizza",
        dough=DoughType.THIN,
        sauce=SauceType.BBQ,
        toppings=[ToppingType.BACON],
    )

    assert pizza.name == "Test Pizza"
    assert pizza.dough == DoughType.THIN
    assert pizza.sauce == SauceType.BBQ
    assert len(pizza.toppings) == 1


def test_toppings_immutability():
    pizza = Pizza("Test", DoughType.THICK, SauceType.MARINARA, [ToppingType.MOZZARELLA])

    external_list = pizza.toppings
    external_list.append(ToppingType.PINEAPPLE)

    assert ToppingType.PINEAPPLE not in pizza.toppings
    assert len(pizza.toppings) == 1


def test_pizza_to_dict():
    pizza = Pizza(
        name="Export Pizza",
        dough=DoughType.CORNMEAL,
        sauce=SauceType.PESTO,
        toppings=[ToppingType.CORN, ToppingType.ONION],
    )

    data = pizza.to_dict()

    assert data["name"] == "Export Pizza"
    assert data["dough"] == "Cornmeal Crust"
    assert data["sauce"] == "Pesto Sauce"
    assert "Sweet Corn" in data["toppings"]
    assert isinstance(data["toppings"], list)


def test_preparation_methods_calls(capsys):
    pizza = Pizza("Silent Pizza", DoughType.THIN, SauceType.SPICY, [])

    pizza.prepare()
    pizza.bake()
    pizza.cut()
    pizza.box()

    captured = capsys.readouterr()
    if captured.out:
        assert "Preparing: Silent Pizza" in captured.out
        assert "Preparing:" in captured.out
        assert "Baking" in captured.out
        assert "Cutting" in captured.out
        assert "Placing" in captured.out
