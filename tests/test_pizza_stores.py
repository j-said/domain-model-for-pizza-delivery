import pytest
from test_data import PIZZA_RECIPE_DATA

@pytest.mark.parametrize(
    "store_fixture_name, pizza_type, name, dough, sauce, toppings", PIZZA_RECIPE_DATA
)
def test_all_pizzas_recipes(
    store_fixture_name, pizza_type, name, dough, sauce, toppings, request
):
    store = request.getfixturevalue(store_fixture_name)

    pizza = store.create_pizza(pizza_type)

    assert pizza.name == name
    assert pizza.dough == dough
    assert pizza.sauce == sauce
    assert pizza.toppings == toppings
    assert isinstance(pizza.toppings, list)
    assert len(pizza.toppings) > 0


def test_create_pizza_invalid_type_exception(all_stores):
    class FakeType:
        pass

    for store in all_stores:
        with pytest.raises(ValueError) as excinfo:
            store.create_pizza(FakeType())
        
        assert "Error" in str(excinfo.value)


def test_pizza_recipe_uniqueness_across_cities(all_stores, pizza_type):
    pizzas = [store.create_pizza(pizza_type) for store in all_stores]

    recipes = []
    for p in pizzas:
        signature = (p.dough, p.sauce, tuple(p.toppings))
        recipes.append(signature)

    unique_recipes = set(recipes)

    error_msg = (
        f"Found recipe duplicate for '{pizza_type.value}'!\n"
        f"Total stores: {len(all_stores)}\n"
        f"Unique recipes found: {len(unique_recipes)}"
    )

    assert len(unique_recipes) == len(recipes), error_msg


def test_each_store_implements_each_pizza(all_stores, pizza_type):
    for store in all_stores:
        pizza = store.create_pizza(pizza_type)

        assert pizza is not None
        assert pizza.dough is not None
        assert len(pizza.toppings) > 0
        assert pizza.name != ""