# Task: Calculate student grade based on marks in 3 subjects.

student_name = input("Enter student's name: ")
mark1 = int(input("Enter marks in subject 1 (between 0 to 100): "))
mark2 = int(input("Enter marks in subject 2 (between 0 to 100): "))
mark3 = int(input("Enter marks in subject 3 (between 0 to 100): "))

total_marks = mark1 + mark2 + mark3

percentage = (total_marks / 300) * 100

print(f"Student name: {student_name}")
print(f"Total marks: {total_marks}")
print(f"Percentage: {percentage}%")

if percentage >= 75:
  print("Grade: A")
elif percentage >= 60:
  print("Grade: B")
elif percentage >= 40:
  print("Grade: C")
else:
  print("Grade: F")