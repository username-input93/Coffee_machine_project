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

def compare_resources():
    """Compares the available amount with the required amount of ingredients"""
    for ingredients, amount in resources.items():
        for menu_coffee_ingredients, menu_coffee_amount in MENU[coffee_choice]["ingredients"].items():
            if amount >= menu_coffee_amount:
                return True
            else:
                return False

def check_inserted_money():
    """sums up the inserted coins and returns the total"""
    print("Please insert coins.")
    quarter = int(input("How many quarters?: ")) * 0.25
    dime = int(input("How many dimes?: ")) * 0.10
    nickel = int(input("How many nickels?: ")) * 0.05
    pennie = int(input("How many pennies?: ")) * 0.01
    change = round(quarter + dime + nickel + pennie, 2)
    return change

def calculate_resources():
    for ingredients, amount in MENU[coffee_choice]["ingredients"].items():
        resources[ingredients] -= amount

def check_for_missing_resources():
    test1 = []
    for a, b in MENU[coffee_choice]["ingredients"].items():
        test1.append(b)
    if test1[0] > resources["water"]:
        return "water"
    elif test1[1] > resources["Milk"]:
        return "milk"
    else:
        return "coffee"

while wants_coffe:
    coffee_choice = ask_for_coffee_choice()
    if not coffee_choice == "off":
        coffee_price = MENU[coffee_choice]["cost"]
        if compare_resources():
            inserted_money = check_inserted_money()
            if inserted_money >= coffee_price:
                calculate_resources()
                earned_money += coffee_price
                print(f"Here is your Change: ${inserted_money}.")
                print(f"Here is your {coffee_choice}. Enjoy!")
            else:
                print("Sorry that's not enough money. Money refunded.")
        else:
            print(f"Sorry, there is not enough {check_for_missing_resources()}")
            break
    else:
        print("Goodbye!")
        break