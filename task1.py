menu = {
    "Drinks": {
          "Cola": 5.0,
          "Juice": 7.0
    },
    "Entrees": {
          "Burger": 20.0,
          "Pizza": 25.0
    },
    "Sides": {
          "Fries": 8.0,
          "Salad": 10.0
    }
}

def print_menu():

    


    print("--- Welcome to Eat and Drink ---")
    print("Today's Menu:")

    print("Drinks:")
    print(" Cola -", menu["Drinks"]["Cola"], "AED")
    print(" Juice -", menu["Drinks"]["Juice"], "AED")

    print("Entrees:")
    print(" Burger -", menu["Entrees"]["Burger"], "AED")
    print(" Pizza -", menu["Entrees"]["Pizza"], "AED")

    print("Sides:")
    print(" Fries -", menu["Sides"]["Fries"], "AED")
    print(" Salad -", menu["Sides"]["Salad"], "AED")