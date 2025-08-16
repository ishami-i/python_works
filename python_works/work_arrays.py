fruits = ['apple', 'avocado', 'orange', 'banana', 'mango']
print(fruits)
print(fruits[1])
print(fruits[3])

new_fruit = input("Enter your fruit: ")
fruits.append(new_fruit)
print(fruits)

students_grades = {"ishami":"9", "kevin":"9.2", "kenia":"9.4"}
print(students_grades["ishami"])
for student, grades in students_grades.items():
    print(f"{student} has this {grades} out of 10")
    