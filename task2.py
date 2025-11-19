from task1 import menu

class Combo:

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




