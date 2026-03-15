# Day 1

# import numpy as np
# students = np.array(["Aung","Mya","Calvin","Jack","Chole"])

# marks = np.array([
#     [79,92,60],
#     [85,59,73],
#     [70,75,62],
#     [90,87,65],
#     [87,69,88]
# ])

# a =[10,20,30]
# a = np.array([10,20,30])

# print(a+5)

# a.sum()
# a.mean()
# a.min()
# a.max()

# marks = np.array([
#     [79,92,60],
#     [85,59,73],
#     [70,75,62]
# ])
# print(marks)


# Axis concept(very important)
# Column total
# marks.sum(axis=0)
# print(marks.sum(axis=0))

# Row total
# marks.sum(axis = 1)
# print(marks.sum(axis=1))

# print("Average:",marks.mean().round(2))
# print("Maximum:",marks.max())
# print("Minium:",marks.min())

# 1. Total marks for each student
# total_marks = marks.sum(axis=1)

# 2. Average marks for each student
# average_marks = marks.mean(axis = 1)

# 3. Highest and lowest total
# highest_total = total_marks.max()
# lowest_total = total_marks.min()

# 4. Pass/Fail
# Rule: average>=50 = pass,otherwise fail
# result = np.where(average_marks>=50,"Pass","Fail")

# 5.Subject-wise average
# subject_average = marks.mean(axis = 0)
# grade = np.where(average_marks>=80,"Distinction",
#         np.where(average_marks>=70,"Merit",
#         np.where(average_marks>=50,"Pass","Fail")))

# display student result
# print("Student Result Report")
# print("-"*40)

# for i in range(len(students)):
#     print("Name:",students[i])
#     print("Total:",total_marks[i])
#     print("Average:",round(average_marks[i],2))
#     print("Result:",result[i])
#     print("Grade:",grade[i])
#     print("-"*40)

# print("Highest Total:",highest_total)
# print("Lowst Total:",lowest_total)
# print("-"*40)
# print("Subject Averages: ")
# print("-"*40)
# print("Math: ",round(subject_average[0],2))
# print("Englis: ",round(subject_average[1],2))
# print("Science: ",round(subject_average[2],2))

# Practice 2
# import numpy as np
# students = np.array(["Ivy","Miya","May","Scarlet","Jane"])
# total = np.array([240,200,260,220])

# top_index = total.argmax()
# print("Top students: ",students[top_index])

# low_index = total.argmin()
# print("lowest student: ",students[low_index])

# rank_index = total.argsort()
# print("Ranking order: ",students[rank_index]) #lowest -> highest

# print("Ranking order: ",students[total.argsort()[::-1]])
#highest -> lowest

# marks = np.array([50,69,92,86])
# print(marks.argmin())
# print(marks.argsort())

# Practice 3
# With numpy data
# import numpy as np
# marks = np.array([80,58,70,46,99])
# names = ["Kane","Max","Kuu","June","May"]

#Convert numpy to pandas
# import pandas as pd
# df = pd.DataFrame({
#     "Names: ":names,
#     "Marks: ": marks
# })
# print(df)

# Perform Pandas Analysis
# print("Average: ", df["Marks: "].mean())
# print("Top students: ")
# print(df[df["Marks: "] == df["Marks: "].max()])

# Visualization with numpy data
# import matplotlib.pyplot as plt
# students= ["Kane","Max","Kuu","June","May"]
# marks = np.array([80,58,70,46,99])
# plt.bar(students,marks)
# plt.title("Students Marks")
# plt.xlabel("Students")
# plt.ylabel("Marks")
# plt.show()

# Histogram Visualization
# plt.hist(marks)
# plt.title("Marks Distinction")
# plt.show()

# Day 2

# class Dog:
#     species = "Canine"

    # buliding constructor
    # def __init__(self,name,age):
    #     self.name = name
    #     self.age =age
    
    # def bark(self):
    #     print(f"{self.name} says Woof!")

# Create objects
# dog1 = Dog("Buddy",3)
# dog2 = Dog("Charlie",5)

# Access attributes
# print(dog1.name)
# print(dog2.age)

# Call methods
# dog1.bark()
# dog2.bark()

# class Car:
    # Class attribute
    # category = "Vehicle"

    # Constructor (initializer method)
    # def __init__(self,brand,model):
        # Instance attributes
        # self.brand = brand
        # self.model = model

    # Instance method
    # def display_info(self):
    #     print(f"{self.brand} {self.model} - {self.category}")
    
    # Creating objects(instance)
# car1 = Car("Marcidies",2025)
# car2 = Car("Toyota",2024) 

# Accessing attributes and calling methods
# print(car1.brand)
# print(car1.model)
# car2.display_info()

# Join statements 
# Join elements of a list with a sperator
# words =["Hello","World","Python"]
# separator = "-"
# result = separator.join(words)
# print(result)

# class Book:
#     def __init__ (self,name,authors,genre,isbn):
#         self.name = name
#         self.authors = authors
#         self.genre = genre
#         self.isbn = isbn

#     def display_info(self):
#         print(f"Book: {self.name}")
#         print(f"Authors: {','.join(self.authors)}")
#         print(f"Genre: {self.genre}")
#         print(f"ISBN: {self.isbn}")

# book1 = Book("The Great Gatsby", ["F.Scott Fitzgerald"] , "Fiction" , "2940-5378-99")
# book2 = Book("Python Crash Course", ["Eric Matthes","Annonymous"],"Programming" , "3948-8922-46")

# book1.display_info()
# print("\n")
# book2.display_info()



        