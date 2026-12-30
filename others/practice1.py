# #Class topper
# print("Class Topper")
# marks = {"Asha": [80, 90, 70], "Ravi": [60, 75, 85], "Meena": [95, 88, 92]}
# average = {student: sum(scores) / len(scores) for student, scores in marks.items()}
# topper = max(average, key=average.get)
# print(f"The class topper is {topper} with an average score of {average[topper]:.1f}.")

# #Seconde largest number
# print("Second Largest Number")
# numbers = list(set([5, 1, 9, 9, 3]))  # Remove duplicates
# sorted_numbers = sorted(numbers, reverse=True)
# print(f"The second largest number is: {sorted_numbers[1]}")

# #Palindrome Checker
# print("Palindrome Checker")
# name = input("Enter a name: ")
# palindrome = name.lower()[::-1]
# if name.lower() == palindrome:
#     print(f"{name} is a palindrome")
# else:
#     print(f"{name} is not a palindrome")

# #Most fequent word
# print("Most Frequent Word")
# sentence = input("Enter a sentence: ")
# word_counter = {}
# for word in sentence.split():
#     corrected_word = word.lower()
#     word_counter[corrected_word] = word_counter.get(corrected_word, 0) + 1
# word, count = max(word_counter.items(), key=lambda item: item[1])
# print(f"The most frequent word is '{word}' with a count of {count}.")

# #Anagram Checker
# print("Anagram Checker")
# word1 = input("Enter the first word: ")
# word2 = input("Enter the second word: ")
# if sorted(word1.lower()) == sorted(word2.lower()):
#     print(f"{word1} and {word2} are anagrams.")
# else:
#     print(f"{word1} and {word2} are not anagrams.")

#Prime Number Checker
print("Prime Number Checker")
num = [1, 2, 17, 18]
for i in num:
    if i > 1:
        for t in range(2, int(i**0.5) + 1):
            if i % t == 0:
                print(f"{i} is not a prime number.")
                break
        else:
            print(f"{i} is a prime number.")
    else:
        print(f"{i} is not a prime number.")

#Reverse a String
print("Reverse a String")
string = input("Enter a string: ")
reversed_string = " ".join(string.split()[::-1])
print(reversed_string)

