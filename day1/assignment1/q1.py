
sentence = input("Enter a sentence: ")

characters = len(sentence)

words = len(sentence.split())

vowels = 0

for a in sentence:
    if a.lower() in "aeiou":
        vowels += 1

print("Number of characters:", characters)
print("Number of words:", words)
print("Number of vowels:", vowels)
