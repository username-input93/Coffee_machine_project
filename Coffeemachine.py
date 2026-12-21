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

def ask_for_coffee_choice():
    """Prompts the user for a drink choice until a valid option is selected."""
    coffee_type = input("What would you like?: (>espresso<) / (>latte<) / (>cappuccino<): ").lower().strip()
    while coffee_type not in MENU:
        if coffee_type == "report":
            print(f"Water: {resources["water"]}ml\nMilk: {resources["milk"]}ml\nCoffee: {resources["coffee"]}g\nMoney: ${earned_money}")
            coffee_type = input("What would you like?: (>espresso<) / (>latte<) / (>cappuccino<): ").lower().strip()
        elif coffee_type == "off":
            break
        else:
            coffee_type = input("What would you like?: (>espresso<) / (>latte<) / (>cappuccino<): ").lower().strip()
    return coffee_type

def compare_and_check_for_missing_resources():
    """compares the available ingredients with the required ingredients, creates a list of the missing ingredients, and returns true or false
    along with the list"""
    ingredients_list = []
    for ingredients, amount in MENU[coffee_choice]["ingredients"].items():
        if amount > resources[ingredients]:
            ingredients_list.append(ingredients)
    return len(ingredients_list) == 0, ingredients_list

def check_inserted_money():
    """sums up the inserted coins and returns the total"""
    print("Please insert coins.")
    while True:
        try:
            quarters = int(input("How many quarters?: ")) * 0.25
            dimes = int(input("How many dimes?: ")) * 0.10
            nickels = int(input("How many nickels?: ")) * 0.05
            pennies = int(input("How many pennies?: ")) * 0.01
            if quarters < 0 or dimes < 0 or nickels < 0 or pennies < 0:
                print("The value must not be negative.")
                continue
            return round(quarters * 0.25 + dimes * 0.10 + nickels * 0.05 + pennies * 0.01, 2)
        except ValueError:
            print("Please enter valid integers!")

def calculate_resources():
    """subtracts the required resources from the available resources"""
    for ingredients, amount in MENU[coffee_choice]["ingredients"].items():
        resources[ingredients] -= amount

def calculate_user_change(paid, cost):
    """calculates the change for the user."""
    user_change = paid - cost
    return round(user_change, 2)

while True:
    coffee_choice = ask_for_coffee_choice()
    if coffee_choice != "off":
        coffee_price = MENU[coffee_choice]["cost"]
        enough, missing_ingredients_list = compare_and_check_for_missing_resources()
        if enough:
            inserted_money = check_inserted_money()
            if inserted_money >= coffee_price:
                calculate_resources()
                earned_money += coffee_price
                change = calculate_user_change(inserted_money, coffee_price)
                print(f"Here is your Change: ${change}.")
                print(f"Here is your {coffee_choice}. Enjoy!")
            else:
                print("Sorry that's not enough money. Money refunded.")
        else:
            print(f"Sorry, there is not enough {", ".join(missing_ingredients_list)}. Machine needs to be refilled.")
            break
    else:
        print("Goodbye!")
        break