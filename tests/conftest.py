import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pizza_related.pizza_stores import LvivPizzaStore, KyivPizzaStore, DniproPizzaStore
from pizza_related.ingredients import PizzaType


@pytest.fixture(scope="module")
def lviv_store():
    return LvivPizzaStore()


@pytest.fixture(scope="module")
def kyiv_store():
    return KyivPizzaStore()


@pytest.fixture(scope="module")
def dnipro_store():
    return DniproPizzaStore()


@pytest.fixture
def all_stores():
    return [LvivPizzaStore(), KyivPizzaStore(), DniproPizzaStore()]


@pytest.fixture(params=list(PizzaType))
def pizza_type(request):
    return request.param
