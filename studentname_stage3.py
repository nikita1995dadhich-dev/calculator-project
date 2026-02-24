student_name = input("enter name of student :")
english_marks = int(input("Enter English marks (0-100): "))
science_marks = int(input("Enter Science marks (0-100): "))
maths_marks = int(input("Enter Maths marks (0-100): "))
grade = ''

if 0 <= english_marks <= 100 and 0 <= science_marks <=100 and 0 <= maths_marks <= 100:
    total = english_marks + science_marks + maths_marks
    percentage = (total /300) * 100
    if percentage >= 75:
        grade = 'A'
    elif percentage >= 60:
        grade = 'B'
    elif percentage >= 40:
        grade = 'C'
    else:
        grade = 'F'
    print(student_name)
    print("Total:",total,"/300")
    print("Percentage:",percentage,"%")
    print("Grade:",grade)
else:
    print("Marks must be in 0 to 100 value .")
    

