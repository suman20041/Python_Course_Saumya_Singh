# Create class Student that takes 3 marks and has a method average().


class Student:

    def __init__(self,num1,num2,num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
        
    def average(self):
        avgnum = self.num1 + self.num2 + self.num3
        average = avgnum /3
        print(average)
        # return average

student1 = Student(98,89,99)
student1.average()
# print(student1.average() )   
# Is line mein 2 kaam ho rahe hain:
# 1. student1.average() method dobara execute hota hai. Isliye method ke andar wala print(average) dobara value print karta hai.
# 2. Outer print() method ke return value ko print karta hai.
# Lekin aapke method mein return nahi hai.

# Python jab kisi function ya method mein explicit return nahi paata, toh automatically None return karta hai.  






# class Student:

#     def __init__(self,name,listOfMarks):
#         #   name and listofmarks ko initialize kiye 
#         self.name = name
#         self.listOfmarks = listOfMarks
#     def average(self):
#         sum = 0
#         for eachValue in self.listOfmarks:
#             sum = sum + eachValue

#         average = sum /3
#         print("Average is: ",average)  


# student1 = Student("Suman",[90,98,99])
# student1.average()

