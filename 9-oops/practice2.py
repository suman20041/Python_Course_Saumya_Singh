# 2. Create a class Laptop with attributes: brand, RAM, price. Create 2 objects
# with different values.

class Laptop: # most same attribute details are write inside the class  because all object can easily access class level attribute.
    brand = "default"
    RAM = "default 8GB"
    price = "default 1 Lakh"

laptop1 = Laptop()  
laptop1.brand = "Macbook" # object ki madhyam sai hamne attribute access kiya aur value change kardiya... it's priority more then the class level attribute value
laptop1.RAM = "16GB"
print("Laptop1 Brand - ",laptop1.brand)

laptop2 = Laptop()
laptop2.brand = "Dell"
print("Laptop2 Brand - ",laptop2.brand)
