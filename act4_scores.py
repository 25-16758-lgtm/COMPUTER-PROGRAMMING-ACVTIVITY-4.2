
# Task 2: Class Scores

# Ask how many students
students = int(input("Students: "))

# Create an empty list for scores
scores = []

# Ask for each student's score
for i in range(students):
    score = float(input(f"Score {i + 1}: "))
    scores.append(score)

# Calculate total, average, and highest score
total = sum(scores)
average = total / len(scores)
highest = max(scores)

# Display the results
print("\nTotal:", total)
print("Average:", format(average, ".2f"))
print("Highest:", highest)
