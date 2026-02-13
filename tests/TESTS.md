# `tests/` Directory Structure
```
tests/
├── conftest.py                   # Global settings and fixtures (Stores, PizzaType)
├── test_data.py                  # Data for parameterized tests (pizza recipes)
├── test_pizza_processing.py      # Unit tests for Pizza class (initialization, prep methods)
├── test_pizza_stores.py          # Factory tests (Stores): recipe verification per city
├── test_storage.py               # Data persistence tests (file system mocking)
└── test_interactions_in_main.py  # Integration/UI tests (CLI inputs)
```
## Detailed Module Description

### 1. `test_pizza_processing.py`
Validates the base `Pizza` class:
* Correct attribute initialization.
* Ingredient immutability (toppings list).
* `to_dict()` method for serialization.
* Execution of preparation methods (`prepare`, `bake`, etc.) via `stdout` capturing.

### 2. `test_pizza_stores.py`
Validates the business logic of pizzerias (Lviv, Kyiv, Dnipro):
* **Parametrized Tests:** Uses data from `test_data.py` to verify every ingredient in every pizza type for every city.
* Checks that `PizzaStore` raises an error when ordering an unknown pizza type.
* Verifies recipe uniqueness (e.g., "Pepperoni" in Lviv differs from the Kyiv version).

### 3. `test_storage.py`
Tests the `YamlStorage` class isolated from the real disk (uses `tmp_path`):
* Initialization of an empty file.
* `save` -> `load` flow (data integrity check).
* Appending multiple orders.
* History override (`override_orders`).
* Handling of corrupted files.

### 4. `test_interactions_in_main.py`
Simulates user input in the console (mocking `builtins.input`):
* Handling invalid menu commands.
* Order deletion scenarios (success, invalid index, non-digit input).
* Full history wipe scenario with confirmation (Y/n).
