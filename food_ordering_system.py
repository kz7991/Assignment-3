## Assignment 3 by:

# Khamza Zagliev - 413002459
# Mohammed Hazza - 
# Siddaarth Santhosh Kumar - 




menu = {
    "Drinks": {
          "Cola": 5.0,
          "Juice": 7.0,
          "Sprite": 4.0,
          "Mango-Juice": 8.0
    },
    "Entrees": {
          "Burger": 20.0,
          "Pizza": 25.0,
          "Pasta": 22.0,
          "Shwerma": 15.0
    },
    "Sides": {
          "Fries": 8.0,
          "Salad": 10.0
    }
}


class Combo:

    __slots__ = ["Drinks", "Entrees", "Sides", "Total_Price"]

    def __init__(self, Drinks, Entrees, Sides, Total_price = 0.0):

        """Initialize a Combo with chosen items and optional starting total.

        Args:
            Drinks (str): name of the chosen drink.
            Entrees (str): name of the chosen entrée.
            Sides (str): name of the chosen side.
            Total_price (float, optional): initial price (default 0.0).
        """

        self.Drinks = Drinks
        self.Entrees = Entrees
        self.Sides = Sides
        self.Total_Price = Total_price

    def get_total(self):

        """Compute and return the total price for this combo.

        Looks up each selected item in the module-level menu and adds its price
        to this combo's Total_Price, then returns Total_Price.
        """

        if self.Drinks in  menu["Drinks"]:

            self.Total_Price += menu["Drinks"][self.Drinks]

        if self.Entrees in  menu["Entrees"]:

            self.Total_Price += menu["Entrees"][self.Entrees]

        if self.Sides in  menu["Sides"]:

            self.Total_Price += menu["Sides"][self.Sides]

        return self.Total_Price
    
    def display_combo(self):

        """Print a human-readable description and price of this combo."""

        print("Combo Details:")
        print(f"Drink: {self.Drinks} | Entrée: {self.Entrees} | Side: {self.Sides}")
        print(f"Total Combo Price: {self.Total_Price} AED")


class Order:

    __slots__ = ["order_id", "combos", "total_amount"]

    def __init__(self, order_id, combos = [], total_amount = 0):

        """Create an Order with an identifier, optional combos list and total.

        Args:
            order_id (int): unique identifier for the order.
            combos (list, optional): existing list of Combo objects (default []).
            total_amount (float, optional): starting total amount (default 0).
        """

        self.order_id = order_id
        self.combos = combos
        self.total_amount = total_amount

    def add_combo(self, Combo):

        """Add a Combo object to the order and update the order total.

        The Combo's get_total() method is used to determine the combo price.
        """

        self.combos.append(Combo)

        self.total_amount += Combo.get_total()

        

    def display_receipt(self):

        """Print a receipt for the order showing each combo and the total."""

        print(f"Receipt for Order ID: {self.order_id}")
        print("-----------------------------------")
        for i in range(len(self.combos)):

            print(f"Combo {i + 1}:")
            print(f"Drink: {self.combos[i].Drinks} | Entrée: {self.combos[i].Entrees} | Side: {self.combos[i].Sides} | Combo Price: {self.combos[i].Total_Price}")
            print("-----------------------------------")
        
        print(f"Total Amount: {self.total_amount}")


def print_menu():

    """Print the available menu items and their prices to stdout."""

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



    __slots__ = ["Drinks", "Entrees", "Sides", "Total_Price"]

    def __init__(self, Drinks, Entrees, Sides, Total_price = 0.0):

        self.Drinks = Drinks
        self.Entrees = Entrees
        self.Sides = Sides
        self.Total_Price = Total_price

    def get_total(self):

        if self.Drinks in  menu["Drinks"]:

            self.Total_Price += menu["Drinks"][self.Drinks]

        if self.Entrees in  menu["Entrees"]:

            self.Total_Price += menu["Entrees"][self.Entrees]

        if self.Sides in  menu["Sides"]:

            self.Total_Price += menu["Sides"][self.Sides]

        return self.Total_Price
    
    def display_combo(self):

        print("Combo Details:")
        print(f"Drink: {self.Drinks} | Entrée: {self.Entrees} | Side: {self.Sides}")
        print(f"Total Combo Price: {self.Total_Price} AED")


order101 = Order(101)


def combo_constructor():

    """Prompt the user to build a combo, create it, and add it to order101.

    Reads drink, entree, and side from input(), constructs a Combo, and adds
    it to the global order101.
    """

    combo_count = int(input("Enter the amount of combos you need: "))

    for i in range(combo_count):

        drink = input("Enter Drink: ").title().strip()
        if drink.strip() == "":

            print("No Drink will be added to Combo")
        elif drink not in menu["Drinks"]:

            print(f"There is no {drink} in our Drink menu")
            drink = input("Enter Drink: ").title() .strip()

        

        entree = input("Enter Entree: ").title().strip()
        if entree.strip() == "":

            print("No Entree will be added to Combo")
        elif entree not in menu["Entrees"]:

            print(f"There is no {entree} in our Entree menu")
            entree = input("Enter Entree: ").title().strip()
     
        side = input("Enter Side: ").title().strip()
        if side.strip() == "":

            print("No Side will be added to Combo")
        elif side not in menu["Sides"]:

            print(f"There is no {side} in our Sides menu")
            entree = input("Enter Sides: ").title().strip()
       
        a = Combo(drink, entree, side)

        order101.add_combo(a)



def main():

    """Main entry point: show menu, add sample combos, accept one user combo, and print receipt."""


    print_menu()
    combo_constructor()

    #combo_constructor()

    order101.display_receipt()

if __name__ == "__main__":

    main()

