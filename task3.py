from task2 import Combo

class Order:

    __slots__ = ["order_id", "combos", "total_amount"]

    def __init__(self, order_id, combos = [], total_amount = 0):

        self.order_id = order_id
        self.combos = combos
        self.total_amount = total_amount

    def add_combo(self, Combo):

        self.combos.append(Combo)

        self.total_amount += Combo.get_total()

        

    def display_receipt(self):
        print(f"Receipt for Order ID: {self.order_id}")
        print("-----------------------------------")
        for i in range(len(self.combos)):

            print(f"Combo {i + 1}:")
            print(f"Drink: {self.combos[i].Drinks} | Entrée: {self.combos[i].Entrees} | Side: {self.combos[i].Sides} | Combo Price: {self.combos[i].Total_Price}")
            print("-----------------------------------")
        
        print(f"Total Amount: {self.total_amount}")
        

combo1 = Combo("Cola", "Pizza", "Salad")

combo2 = Combo("Juice", "Burger", "Fries")

combo3 = Combo("Cola", "Burger", " ")

b = Order(101)
b.add_combo(a)
b.add_combo(c)
b.add_combo(d)
b.display_receipt()






    