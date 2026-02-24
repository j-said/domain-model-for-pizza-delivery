from datetime import datetime
from pizza_related.ingredients import PizzaType
from pizza_related.pizza_stores import (
    LvivPizzaStore,
    KyivPizzaStore,
    DniproPizzaStore,
    PizzaStore,
)
from storage import YamlStorage
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("pizza_app.log"),  # logs into file
        logging.StreamHandler(),  # logs into console
    ],
)


def get_store_choice() -> PizzaStore:
    print("\n--- Welcome to QA Pizza Automation ---")
    print("1. Lviv")
    print("2. Kyiv")
    print("3. Dnipro")

    choice = input("Enter choice (1-3): ").strip()

    match choice:
        case "1":
            return LvivPizzaStore()
        case "2":
            return KyivPizzaStore()
        case "3":
            return DniproPizzaStore()
        case _:
            print("Invalid city. Defaulting to Kyiv.")
            return KyivPizzaStore()


def get_pizza_choice() -> PizzaType:

    print("\nSelect Pizza Type:")
    print("1. Cheese")
    print("2. Pepperoni")
    print("3. Veggie")
    print("4. Clam (Seafood)")

    choice = input("Enter choice (1-4): ").strip()

    match choice:
        case "1":
            return PizzaType.CHEESE
        case "2":
            return PizzaType.PEPPERONI
        case "3":
            return PizzaType.VEGGIE
        case "4":
            return PizzaType.CLAM
        case _:
            print("Unknown type. We will make you a Cheese pizza.")
            return PizzaType.CHEESE


def create_pizza_handle(storage: YamlStorage, store: PizzaStore, client_name: str):
    pizza_type = get_pizza_choice()

    try:
        pizza = store.order_pizza(pizza_type)

        order_record = {
            "client": client_name,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "city": store.__class__.__name__,
            "pizza_details": pizza.to_dict(),
        }
        storage.save_order(order_record)

    except ValueError as e:
        print(f"Error: {e}")


def load_and_print_history(storage: YamlStorage):
    history = storage.load_orders()
    if not history:
        print("No orders yet.")
        return

    for i, order in enumerate(history, 1):
        pizza = order["pizza_details"]
        print(
            f"{i}. {order['client']:5} : {pizza['name']} ({order['city']}): {order['time']};"
        )
        print(f"   Toppings: {', '.join(pizza['toppings'])}\n")
    return history


def main():

    storage = YamlStorage("pizza_history.yml")
    store = get_store_choice()
    client_name = input("Enter your name: ").strip()

    print(f"You are now in {store.__class__.__name__}")

    while True:
        print("\n=== MAIN MENU ===\n")
        print("1. Order a Pizza")
        print("2. Delete the order")
        print("3. View Order History")
        print("4. Clear the histrory")
        print("5. Exit")

        command = input("\nChoose action: ").strip()

        match command:
            case "1":
                create_pizza_handle(storage, store, client_name)

            case "2":
                history = load_and_print_history(storage)
                if history:
                    try:
                        idx = int(input("Enter number to delete: ")) - 1
                        if 0 <= idx < len(history):
                            removed = history.pop(idx)
                            storage.override_orders(history)
                            print(
                                f"Deleted: {removed['pizza_details']['name']}'s order"
                            )
                        else:
                            print("Invalid number.")
                    except ValueError:
                        print("Please enter a digit.")

            case "3":
                print("\n--- Order History ---")
                history = load_and_print_history(storage)
                continue

            case "4":
                answer = str(input("You sure you wanna wipe the data, pal? (Y/n)\n"))
                match answer.lower():
                    case "n" | "no":
                        print("Aborting...")
                        continue

                    case "y" | "yes":
                        print("Clearing...")
                        storage.override_orders(list())
                        print("Done!")

                    case _:
                        print("Invalid value. Returning...")
                        continue

            case "5":
                print("Goodbye! Have a tasty day!")
                break

            case _:
                print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
