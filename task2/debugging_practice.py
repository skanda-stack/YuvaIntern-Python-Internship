
# YuvaIntern Task 2
# Debugging and Code Quality

def calculate_average(marks):
    if not marks:
        return 0

    total = sum(marks)
    average = total / len(marks)

    return average


student_marks = [85, 90, 78, 95, 88]

result = calculate_average(student_marks)

print("Student Marks:", student_marks)
print("Total Marks:", sum(student_marks))
print("Average Marks:", result)

if result >= 90:
    print("Excellent Performance")
elif result >= 75:
    print("Good Performance")
else:
    print("Needs Improvement")
