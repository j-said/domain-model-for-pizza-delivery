from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import main


def test_main_invalid_menu_commands(monkeypatch):
    """
    Scenario:
    1. User enters "99" (no such option).
    2. User enters "abc" ("must be int")
    3. User enters "5" (Exit).
    Expect: "Invalid command" + waiting.
    """
    user_inputs = ["99", "abc", "5"]

    with patch("builtins.input", side_effect=user_inputs):
        with patch("main.YamlStorage"):
            main()


def test_delete_order_scenarios():
    """
    Covers case "2" (Delete):
    1. Trying to delete from empty list.
    2. Trying invalid index (index out of bounds).
    3. Entering not a number.
    4. Successful Deletion.
    """
    fake_order = {
        "client": "Test",
        "city": "Lviv",
        "time": "now",
        "pizza_details": {"name": "Pizza", "toppings": []},
    }

    with patch("main.YamlStorage") as MockStorage:
        storage_mock = MockStorage.return_value

        storage_mock.load_orders.return_value = [fake_order]

        # "2" (Delete Menu) -> "999" (Invalid number)
        # "2" (Delete Menu) -> "abc" (Not a number)
        # "2" (Delete Menu) -> "1" (Success)
        # "5" (Exit)
        inputs = ["2", "999", "2", "abc", "2", "1", "5"]

        with patch("builtins.input", side_effect=inputs):
            main()

        assert storage_mock.override_orders.call_count == 1
        args, _ = storage_mock.override_orders.call_args
        assert args[0] == []


def test_wipe_history_logic():
    """
    Сценарій:
    1. User selects "4" (Clear).
    2. System asks? User tipes "no"
    3. User selects "4" (Clear).
    4. System asks? User tipes "yes"
    5. Exit.
    """
    with patch("main.YamlStorage") as MockStorage:
        storage_mock = MockStorage.return_value

        # Inputs: Menu(4) -> "no" -> Menu(4) -> "yes" -> Menu(5)
        inputs = ["4", "no", "4", "yes", "5"]

        with patch("builtins.input", side_effect=inputs):
            main()

        assert storage_mock.override_orders.call_count == 1
        assert storage_mock.override_orders.call_args[0][0] == []

