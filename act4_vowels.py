
# Task 3: Vowel Counter

# Ask the user to enter a sentence
sentence = input("Sentence: ")

# Initialize the vowel counter
vowel_count = 0

# Check every character in the sentence
for letter in sentence:
    if letter.lower() in "aeiou":
        vowel_count += 1

# Display the total number of vowels
print("Vowels:", vowel_count)
