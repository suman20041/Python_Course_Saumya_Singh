# Create static method to validate if a number is even.

class Valeven:

    @staticmethod
    def even(i):
        if i % 2 == 0:
            print("Even number")
        else:
            print("Odd number")  

Valeven.even(10)

# @staticmethod ka matlab hai:
# - Is method ko call karne ke liye object banana compulsory nahi hai.
# - Isme self parameter ki zarurat nahi hoti.
# - Isko directly class name se call kar sakte hain.