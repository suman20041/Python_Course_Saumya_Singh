
class Student:
    schoolName = "ABC School"

    def __init__(self,name,course): # name and course object ka janekaro
        # print("Whenever a new object is created I am called automatically")
        # print(self)
        # print(self.name) # error 'Student' object has no attribute 'name'
        
        # assignment opertaion
        self.name = name #use object ka kya name hai name ko assign kare 
        self.course = course #use object ka kya course hai course ko assign kare


student1 = Student("Suman","BTech")  # init method will be called  
# print(student1.schoolName)
# print("Student 1", student1)
print("Student1 Name -",student1.name)
print("Student1 Course -",student1.course)

student2 = Student("Baisakhi", "Bsc")     
# print(student2)   
print("Student2 Name -",student2.name)
print("Student2 Course -",student2.course)