"""
# TAKING INPUT AS INT AND ALSO USING F-STRING TO PRINT OUTPUT
result = int(input("Enter your final marks: "))
#print("Your total marks are: ", result)

print(f"Your total marks are {result}")


score = int(input("Enter the total score: "))

if score >= 800:
    print("This team is selected to play tournament")

elif 500 <= score <= 799:
    print("This team need to play decider match")

else:
    print("This is not selected for tournament")


fruits = ["mango", "apple", "banana"]

fruits.append("pineapple")
print(fruits)



name = ["harsha", "reddy", "vardhan", "gopannola"]

if "harsha" in name:
    print("Yes, Harsha is present in name list")
    

age = int(input("Please, enter your age: "))

if age >= 18:
    print(f"You passed the age test, you are {age}, it means you are an adult. Acces garnted")
else:
    print(f"You failed in Test as you are only {age}, Access denied")

 
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")
   

count = 1

while count <= 5:
    print(count)
    count += 1

     

password = " "

while password != "1234":
    password = input("Enter password: ")

print("Access Granted")

while True:
    word = input("Type stop to end: ")

    if word == "stop":
        break

    print("You typed:", word)


number = 1

while number <= 10:
    if number == 5:
        break
    print(number)
    number += 1
   

number = 0

while number < 5:
    number += 1

    if number == 3:
        continue

    print(number)
     

num = 1
while num <= 10:
    print(num)

    num += 1


num = 10

while num >= 1:
    print(num)

    num -= 1


for i in range(10):
    print(i)

for i in range(1, 100, 2):
    print(i)


name = "Harsha Reddy"

for i in name:
    print(i)

number = int(input("Enter the number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
    
for i in range(10, 0, -1):
    print(i)

for i in range(1, 11):
    print("Harsha")

   

f = open("myfile.txt", 'a')
f.write("\nNow im learning Python file handling\n and thankyou")
f.close()


f = open("myfile.txt", "r")

print(f)



import re

m = re.findall("[e]","welcome")

print(m)
 


import re

print(re.search("e","welcome"))

"""

"""
THIS IS SAMPLE CODE USING FUNCTIONS, ITERATOR, TRY-EXCEPT, AND FILE HANDLING

"""

def read_students(filename):

    try:
        file = open(filename, "r")
        lines = file.readlines()

        file.close()

        print(lines)
        print(len(lines))

        return(iter(lines))
    
    except FileNotFoundError:

        print("Error: File not found.")
        return iter([])
    
def process_students(students_iterator):

    print("Student Results")
    print("-" * 30)

    for student in students_iterator:

        try:
            name, marks = student.strip().split(",")
            
            marks = int(marks)

            if marks >= 40:
                result = "PASS"
            else:
                result = "Fail"

            print(f"Name : {name}")
            print(f"Marks : {marks}")
            print(f"Result : {result}")

        except ValueError:
            print("Invalid date: ", student)

def main():

    students = read_students("students.txt")

    process_students(students)

main()