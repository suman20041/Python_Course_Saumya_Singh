# class creation
class Vahicle:
    # attributes define the class property
    color = "black" #attribute - Whatever variable we create inside the class that is aclled attribute
    petrolOrDiesel = "petrol" #attribute
    mileage = "10" #attribute

    def start():   #methods - whatever function we create inside the class that is called methods
        print("When you press clutch and accelerator then vehicle is started")

#object creation
car = Vahicle()   
car.color = "pink" #Each object value change
print(car.color) 

bike = Vahicle()
print(bike.color)

aeroplane = Vahicle()
print(aeroplane.mileage)
print(aeroplane.color)

# we created one class and 3 objects of that class