students = {}
user_number = int(input("Enter a number: "))
for i in range(1, user_number + 1):
    student_name = input(f"Enter the name of the {i} student: ")
    if student_name in students:
        print("The name is already in use")
        continue
    marks = []
    students[student_name] = marks
    mark = int(input(f"Enter the mark of the {i} student: "))
    while mark > 0:
        marks.append(mark)
        mark = int(input(f"Enter the mark of the {i} student: "))
    else:
        continue
print("The average marks of the students are:")
for student, marks in students.items():
    print(f"{student} : {sum(marks) / len(marks)}")


