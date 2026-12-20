MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

missing_ingredients_list = []
earned_money = 0
wants_coffe = True

def ask_for_coffee_choice():
    """Prompts the user for a drink choice until a valid option is selected."""
    coffee_type = input("What would you like?: (espresso/latte/cappuccino)").lower().strip()
    while coffee_type not in MENU:
        if coffee_type == "report":
            print(f"Water: {resources["water"]}ml\nMilk: {resources["milk"]}ml\nCoffee: {resources["coffee"]}g\nMoney: ${earned_money}")
            coffee_type = input("What would you like?: (espresso/latte/cappuccino)").lower().strip()
        elif coffee_type == "off":
            break
        else:
            coffee_type = input("What would you like?: (espresso/latte/cappuccino)").lower().strip()
    return coffee_type

def compare_and_check_for_missing_resources(ingredients_list):
    """Compares the available resources with the required resources, adds any insufficient resources to a list, and returns true or false."""
    for ingredients, amount in MENU[coffee_choice]["ingredients"].items():
        if MENU[coffee_choice]["ingredients"][ingredients] > resources[ingredients]:
            ingredients_list.append(ingredients)
        elif len(ingredients_list) != 0:
            return False
        else:
            return True
    return None

def check_inserted_money():
    """sums up the inserted coins and returns the total"""
    print("Please insert coins.")
    while ValueError:
        try:
            quarter = int(input("How many quarters?: ")) * 0.25
            dime = int(input("How many dimes?: ")) * 0.10
            nickel = int(input("How many nickels?: ")) * 0.05
            pennie = int(input("How many pennies?: ")) * 0.01
            added_up_change = round(quarter + dime + nickel + pennie, 2)
            return added_up_change
        except ValueError:
            print("Please enter valid integers!")
    return None


def calculate_resources():
    """subtracts the required resources from the available resources"""
    for ingredients, amount in MENU[coffee_choice]["ingredients"].items():
        resources[ingredients] -= amount

def calculate_change(one, two):
    """calculates the change for the user."""
    return one - two

while wants_coffe:
    coffee_choice = ask_for_coffee_choice()
    if not coffee_choice == "off":
        coffee_price = MENU[coffee_choice]["cost"]
        if compare_and_check_for_missing_resources(missing_ingredients_list):
            inserted_money = check_inserted_money()
            if inserted_money >= coffee_price:
                calculate_resources()
                earned_money += coffee_price
                change = calculate_change(inserted_money, coffee_price)
                print(f"Here is your Change: ${change}.")
                print(f"Here is your {coffee_choice}. Enjoy!")
            else:
                print("Sorry that's not enough money. Money refunded.")
        else:
            print(f"Sorry, there is not enough {missing_ingredients_list}")
            break
    else:
        print("Goodbye!")
        break