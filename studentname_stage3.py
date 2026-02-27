Student_name = input("Enter student's name : ")
sub1 = int(input("Enter mark of subject 1(0-100) : "))
sub2 = int(input("Enter mark of subject 2(0-100) : "))
sub3 = int(input("Enter mark of subject 3(0-100) : "))

print(f"\n{Student_name}")
Total_marks = sub1 + sub2 + sub3
print(f"Total : {Total_marks}/300" )
Percentage = round((Total_marks/300) * 100,2)
print(f"Percentage : {Percentage}%")

if Percentage >= 75:
    Grade = "A"
elif Percentage < 75 and Percentage >= 60:
    Grade = "B"
elif Percentage < 60 and Percentage >= 40:
    Grade = "C"
else:
    Grade = "F"
    
print(f"Grade : {Grade}")