"""num1 = int(input("Enter first number: "))
num2 = int(input("enter second number: "))
sum = num1 + num2
diffrence = num1 - num2
product = num1 * num2
division = num1 / num2


print("Sum: ",sum , "\nDifference: " , diffrence , "\nProduct: " , product , "\nDivision: " , division)


"""
"""
result = 2**3**2
print(result)
"""
"""
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
"""    
"""
marks = [72,85, 90,66, 78]
print("First element: ", marks[0])
print("Last element: ", marks[-1])
marks[3] = 7
marks.append(95)
print(marks)
marks.sort()
print(marks)"""

"""
points = (4,7)
points[0] = 10
"""
"""
numbers = {1,2,3,3,4}
print(numbers)
numbers.add(5)
print(numbers)

if 2 in numbers:
    print("Yes 2 exist")
"""

"""
student = {
    "Name" : "Mohammed",
    "Age" : 20,
    "Major" : "Computer Science"
}
print(student["Name"])
student["Age"] = 21
student["GPA"] = 3.5
"""
"""

grade = float(input("Enter your grades: "))

if grade >= 90:
    print("A")
elif grade >=80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("F")
else:
    print("F")
"""
"""
for i in range(1,10):
    print("The number: ", i , "The Square: ", i*i)
"""


num = int(input("Enter a number: "))
i = 0
while i < num:
    if i % 2 == 0:
        print(i)
    i = i + 1
