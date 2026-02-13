import yaml
import os

from abc import ABC, abstractmethod
from typing import Any


class Storage(ABC):
    @abstractmethod
    def save_order(self, order_data: dict[str, Any]):
        pass

    @abstractmethod
    def load_orders(self) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    def override_orders(self, orders: list[dict[str, Any]]):
        """Can be used both as Update and Delete"""
        pass


class YamlStorage(Storage):
    def __init__(self, filename: str = "orders.yaml"):
        self.filename = filename

    def save_order(self, order_data: dict[str, Any]):
        """Appends a new order to the YAML file."""

        current_orders = self.load_orders()
        current_orders.append(order_data)

        with open(self.filename, "w", encoding="utf-8") as file:
            yaml.dump(current_orders, file, default_flow_style=False)
        print(f"[Storage] Order saved to {self.filename}")

    def load_orders(self) -> list[dict[str, Any]]:
        """Loads all orders from the YAML file."""

        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r", encoding="utf-8") as file:
            try:
                data = yaml.safe_load(file)
                return data if data else []
            except yaml.YAMLError as exc:
                print(f"[Error] Failed to read YAML: {exc}")
                return []

    def override_orders(self, orders: list[dict[str, Any]]):
        """Rewrites the entire YAML file with the new list."""

        with open(self.filename, "w", encoding="utf-8") as file:
            yaml.dump(orders, file, default_flow_style=False)
        print(f"[Storage] History updated in {self.filename}")
