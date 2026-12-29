

names = []
marks = []

print("STUDENT MARKS ANALYSIS")
print("----------------------")
for i in range(5):
    name = input("Enter student name: ")
    mark = float(input("Enter marks out of 100: "))

    names.append(name)
    marks.append(mark)

# Calculate basic statistics
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)


passed = 0

print("\nSTUDENT RESULTS")
print("----------------------")

for i in range(5):
    if marks[i] >= 40:
        result = "PASS"
        passed += 1
    else:
        result = "FAIL"

    print(names[i], "-", marks[i], "-", result)


print("\nDATA ANALYSIS")
print("----------------------")
print("Total marks:", total)
print("Average marks:", average)
print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Number of students passed:", passed)
print("Number of students failed:", 5 - passed)

if average >= 75:
    print("Overall performance: Excellent")
elif average >= 50:
    print("Overall performance: Good")
else:
    print("Overall performance: Needs Improvement")
