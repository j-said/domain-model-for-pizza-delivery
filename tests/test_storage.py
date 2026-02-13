import pytest
import os
from storage import YamlStorage


@pytest.fixture
def temp_storage(tmp_path):
    temp_file = tmp_path / "test_orders.yaml"
    return YamlStorage(filename=str(temp_file))


def test_storage_initialization(temp_storage):
    assert not os.path.exists(temp_storage.filename)
    assert temp_storage.load_orders() == []


def test_save_and_load_flow(temp_storage):
    order_data = {
        "client": "Test User",
        "city": "Kyiv",
        "pizza_details": {"name": "Test Pizza", "toppings": ["Cheese"]},
    }

    temp_storage.save_order(order_data)
    loaded_data = temp_storage.load_orders()

    assert os.path.exists(temp_storage.filename)
    assert len(loaded_data) == 1
    assert loaded_data[0]["client"] == "Test User"
    assert loaded_data[0]["pizza_details"]["name"] == "Test Pizza"


def test_append_multiple_orders(temp_storage):
    order1 = {"id": 1}
    order2 = {"id": 2}

    temp_storage.save_order(order1)
    temp_storage.save_order(order2)

    data = temp_storage.load_orders()
    assert len(data) == 2
    assert data[0]["id"] == 1
    assert data[1]["id"] == 2


def test_override_orders(temp_storage):
    initial_data = [{"id": 1}, {"id": 2}, {"id": 3}]
    temp_storage.override_orders(initial_data)

    new_data = [{"id": 1}, {"id": 3}]
    temp_storage.override_orders(new_data)

    reloaded = temp_storage.load_orders()
    assert len(reloaded) == 2
    assert reloaded[1]["id"] == 3


def test_load_corrupted_file(temp_storage):
    with open(temp_storage.filename, "w") as f:
        f.write("{invalid_yaml: [ unclosed brackets")

    result = temp_storage.load_orders()
    assert result == []
