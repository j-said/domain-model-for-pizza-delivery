import yaml
import os
import logging
from abc import ABC, abstractmethod
from typing import Any

logger = logging.getLogger(__name__)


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
        logger.debug(f"Storage ініціалізовано з файлом: {filename}")

    def save_order(self, order_data: dict[str, Any]):
        """Appends a new order to the YAML file."""

        current_orders = self.load_orders()
        current_orders.append(order_data)

        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                yaml.dump(current_orders, file, default_flow_style=False)
            logger.info(f"Замовлення успішно збережено у {self.filename}")
        except Exception as e:
            logger.exception(f"Критична помилка при збереженні у {self.filename}")

    def load_orders(self) -> list[dict[str, Any]]:
        """Loads all orders from the YAML file."""

        if not os.path.exists(self.filename):
            logger.warning(
                f"Файл {self.filename} не знайдено. Повертаємо порожній список."
            )
            return []

        with open(self.filename, "r", encoding="utf-8") as file:
            try:
                data = yaml.safe_load(file)
                logger.debug("Дані успішно завантажені з YAML")
                return data if data else []
            except yaml.YAMLError:
                logger.error(f"Помилка формату YAML у файлі {self.filename}")
                return []

    def override_orders(self, orders: list[dict[str, Any]]):
        """Rewrites the entire YAML file with the new list."""

        with open(self.filename, "w", encoding="utf-8") as file:
            yaml.dump(orders, file, default_flow_style=False)
        logger.info(f"Історію оновлено (записано {len(orders)} записів)")
