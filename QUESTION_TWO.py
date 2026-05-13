name = input("Enter student name: ")
score = float(input("Enter score (0-100): "))

if score < 0 or score > 100:
    print("Error: Score must be between 0 and 100.")
    exit()

if score >= 75:
    grade = "Distinction"
    result = "PASS"
elif score >= 60:
    grade = "Merit"
    result = "PASS"
elif score >= 50:
    grade = "Pass"
    result = "PASS"
else:
    grade = "Fail"
    result = "FAIL"

print(f"Student: {name} | Score: {score} | Grade: {grade} | Result: {result}")