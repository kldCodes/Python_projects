studentsMarks={}
studentsGrades={}
print('----------Student Management System---------\n')
print('1.Add student\n2.View students marks\n3.View students grades\n4.Delete student\n5.Exit\n')
choice=int(input('Enter your choice : '))
while choice!=5:
    if choice==1:
        name=input('Enter student name : ')
        marks=list(map(int,input("Enter student marks in 6 subjects (Telugu,Hindi,English,Maths,Science,Social) separated by space : ").split()))
        if len(marks)!=6:
            print("Please enter exactly 6 months")
            continue
        studentsMarks[name]=marks
        grades=[]
        for i in range(0,len(marks)):
            if marks[i]>90:
                grades.append('A')
            elif marks[i]>80:
                grades.append('B')
            elif marks[i]>70:
                grades.append('C')
            elif marks[i]>60:
                grades.append('D')
            else:
                grades.append('F')
        studentsGrades[name]=grades
        print('Student added succefully')
    elif choice==2:
        for student in studentsMarks.keys():
            if not studentsMarks:
                print("No student records found.")
            else:
                print(f'{student} : {studentsMarks[student]}')
    elif choice==3:
        for student in studentsGrades.keys():
            if not studentsMarks:
                print("No student records found.")
            else:
                print(f'{student} : {studentsGrades[student]}')
   
    elif choice==4:
        name=input("Enter student name for deletion : ")
        if name in studentsMarks.keys():
            del studentsMarks[name]
            print('Student added succefully')
        else:
            print("Student is not in the records.")
    elif choice==5:
        break
    choice=int(input('Enter your choice : '))
