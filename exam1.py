

students = []


n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    student_id = input("Enter student id: ")
    full_name = input("Enter full name: ")
    python_score = float(input("Enter python score: "))

    student = {
        "id": student_id,
        "name": full_name,
        "score": python_score
    }


    students.append(student)

print("\n===== ALL STUDENTS =====")

for student in students:
    print("ID:", student["id"])
    print("Name:", student["name"])
    print("Score:", student["score"])
    print("-------------------")


highest_student = students[0]

for student in students:
    if student["score"] > highest_student["score"]:
        highest_student = student

print("\n===== HIGHEST SCORE STUDENT =====")
print("ID:", highest_student["id"])
print("Name:", highest_student["name"])
print("Score:", highest_student["score"])


total = 0

for student in students:
    total = total + student["score"]

average = total / n

print("\nAverage score:", average)


print("\n===== PASSED STUDENTS =====")

for student in students:
    if student["score"] >= 5:
        print(student["name"], "-", student["score"])