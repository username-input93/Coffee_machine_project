# Coffee Machine

A console coffee machine written in Python. It takes an order, checks whether
enough ingredients are left, accepts coins, calculates the change and keeps
track of the remaining resources.

Practice project from the "100 Days of Code" course (Day 15), programmed myself
based on the task description.

## Features
- Three drinks: espresso, latte and cappuccino
- Checks every ingredient before the order and names the missing ones
- Coin input (quarters, dimes, nickels, pennies) with input validation
  (no negative values, no text)
- Calculates the change and rounds money values correctly
- Resources are only used up after a successful payment
- Secret commands for the operator: `report` and `off`

## Menu
| Drink      | Water  | Milk   | Coffee | Price   |
|------------|--------|--------|--------|---------|
| Espresso   | 50 ml  | -      | 18 g   | $1.50   |
| Latte      | 200 ml | 150 ml | 24 g   | $2.50   |
| Cappuccino | 250 ml | 100 ml | 24 g   | $3.00   |

## Coin values
Quarter $0.25, dime $0.10, nickel $0.05, penny $0.01.

## Commands
- `espresso`, `latte`, `cappuccino`: order a drink
- `report`: shows the remaining water, milk, coffee and the earned money
- `off`: turns the machine off

The machine also switches off when an ingredient is missing and has to be refilled.

## How to run
Requires Python 3.12 or newer.

```
python main.py
```

## What I practiced
- Nested dictionaries and looping over them with `.items()`
- Splitting a program into small functions with docstrings
- Returning multiple values from a function
- Input validation with `try` / `except`
- Rounding floating point values
