class fruits:
    def __init__(self, type, price):
        self.type = type
        self.price = price

    def display_details(self):
        print(f"type: {self.type}, price: {self.price}")

# Subclass demonstrating inheritance and polymorphism
class CitrusFruit(fruits):
    def __init__(self, type, price, vitamin_c_content):
        super().__init__(type, price)
        self.vitamin_c_content = vitamin_c_content

    def display_details(self):
        print(f"Citrus Fruit: {self.type}, price: {self.price}, Vitamin C: {self.vitamin_c_content}mg")

# Example usage
fruit1 = fruits("apple", 25) 
fruit2 = fruits("banana", 30)
fruit3 = CitrusFruit("orange", 40, 53)

fruit1.display_details()
fruit2.display_details()
fruit3.display_details()
class fruits:
    def __init__(self,type,price):
        #attribute
        self.type = type
        self.price = price
        #method
    def display_details(self):
       print(f"type:  {self.type} price: {self.price}")
       #object 
fruit1 = fruits("apple" , 25)
fruit2 = fruits("banana", 30)
fruit1.display_details()
fruit2.display_details()

