# QA Pizza Automation

A CLI-based pizza ordering system demonstrating OOP patterns, data persistence, and comprehensive testing.

## Features
* **3 Store Locations:** Lviv, Kyiv, Dnipro (each with unique recipes).
* **CRUD Operations:** Order pizza, view history, delete orders, wipe data.
* **Persistence:** Auto-saves all data to `pizza_history.yml`.
* **Test Coverage:** Full `pytest` suite for logic, factories, and storage.

## Setup
Recreate your environment (since you deleted it) and install dependencies:

```bash
# 1. Create venv
python -m venv venv

# 2. Activate venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install requirements
pip install -r requirements.txt

```

## Usage

Start the application:

```bash
python main.py

```

Follow the on-screen prompts to select a city, choose a pizza type, and manage your order history.

## Testing

Run the test suite to verify logic and storage:

```bash
pytest

```

## Project Structure

* `main.py` - Entry point and CLI interface.
* `storage.py` - YAML file handling.
* `pizza_related/` - Domain logic (Pizza, Stores, Ingredients).
* `tests/` - Unit and integration tests.
