from models.student import Student
from services.student_service import calculate_average, find_topper

s1 = Student("Arjit",100)
s2 = Student("Rahul",95)
s3 = Student("Radhika", 99)

student = [s1,s2,s3]

average = calculate_average(student)

print(f"Average {average}")

topper = find_topper(student)

print(f"Topper {topper}")