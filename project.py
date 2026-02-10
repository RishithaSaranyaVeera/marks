#Student Result Management System
#List of all students
students=[]

n=int(input("Number of students: "))

for i in range(n):
    name=input(f"Enter student name {i+1}: ")
    roll_no=int(input("Enter student roll no: "))

    #List of marks
    marks=[]
    for j in range(5):
        mark=int(input(f"Enter marks of subject {j+1}: "))
        marks.append(mark)
    
    # Calculations
    total=sum(marks)
    average=total/len(marks)
    percentage=(total/(len(marks)*100))*100

    # Grade Assignment
    if percentage>90:
        Grade="A"
    elif percentage>80:
        Grade="B"
    elif percentage>70:
        Grade="C"
    elif percentage>60:
        Grade="D"
    elif percentage>50:
        Grade="E"
    elif percentage>40:
        Grade="F"
    else:
        Grade="Fail"

    # Create student dictionary
    student={
        "Name":name,
        "Roll_no":roll_no,
        "marks":marks,
        "total":total,
        "Average":average,
        "percentage":percentage,
        "Grade":Grade
    }

    students.append(student)

print("All students record added successfully")

# Search student
search_roll=int(input("Enter roll number of student to save: "))
found=False

with open("student.txt","w") as file:
    for s in students:
        if s["Roll_no"]==search_roll:
            found=True
            file.write(f"Name : {s['Name']}\n")
            file.write(f"Roll_no : {s['Roll_no']}\n")
            file.write(f"Marks : {s['marks']}\n")
            file.write(f"Total : {s['total']}\n")
            file.write(f"Average : {s['Average']}\n")
            file.write(f"Percentage : {s['percentage']}\n")
            file.write(f"Grade : {s['Grade']}\n")
            break

if not found:
    print("Student not found")
else:
    print("Student data saved successfully into student.txt")