from enum import Enum


class PizzaType(Enum):
    CHEESE = "cheese"
    PEPPERONI = "pepperoni"
    VEGGIE = "veggie"
    CLAM = "clam"


class DoughType(Enum):
    THIN = "Thin Crust (Italian Style)"
    THICK = "Thick Crust (Traditional)"
    CORNMEAL = "Cornmeal Crust"
    STUFFED = "Cheese Stuffed Crust"


class SauceType(Enum):
    MARINARA = "Marinara Sauce"
    CREAMY_GARLIC = "Creamy Garlic Sauce"
    PESTO = "Pesto Sauce"
    BBQ = "Barbecue Sauce"
    SPICY = "Spicy Chili Sauce"
    ALFREDO = "Alfredo Sauce"


class ToppingType(Enum):
    # Cheeses
    MOZZARELLA = "Mozzarella Cheese"
    PARMESAN = "Parmesan Cheese"
    DORBLU = "Blue Cheese (Dorblu)"
    CHEDDAR = "Cheddar Cheese"
    FETA = "Feta Cheese"

    # Meats
    PEPPERONI = "Sliced Pepperoni"
    BACON = "Crispy Bacon"
    CHICKEN = "Grilled Chicken"
    HAM = "Ham"
    SAUSAGE = "Italian Sausage"

    # Veggies & Fruits
    MUSHROOMS = "Fresh Mushrooms"
    CORN = "Sweet Corn"
    TOMATOES = "Cherry Tomatoes"
    OLIVES = "Black Olives"
    PEPPERS = "Bell Peppers"
    PINEAPPLE = "Pineapple chunks"
    ONION = "Red Onion"
    BASIL = "Fresh Basil"
    SPINACH = "Spinach"

    # Seafood
    CLAMS = "Fresh Clams"
    SHRIMP = "Tiger Shrimp"
    CALAMARI = "Calamari Rings"
