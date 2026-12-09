
# Enter the number of grades
n = int(input("Enter the number of grades: "))

total = 0

# Read the grades using a for loop
for i in range(1, n + 1):
    grade = float(input(f"Enter grade {i}: "))
    total += grade

# Calculate the average
average = total / n

print(f"Average: {average:.2f}")

# Check if the student passed
if average >= 3.0:
    print("The student passed.")
else:
    print("The student failed.")

