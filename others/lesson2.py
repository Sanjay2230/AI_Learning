# nums = [10, 20, 30, 40, 50]
# print("nums[1:4] -> 20,30,40,50")
# print("nums[-2] -> 40")
# print("nums[::-1] -> 50,40,30,20,10")

# score = [72,85,90,65,88]
# print("Hihest score:", max(score))
# print("Lowest score:", min(score))
# print("Average score:", f"{sum(score)/len(score):.1f}")
# score.append(95)
# score.remove(65)
# print("Sorted score high to low:", sorted(score, reverse=True))

# count = 5
# eventCount = 0
# lesson = []
# for i in range(count):
#     value = int(input(f"Enter value: "))
#     if(value % 2 == 0):
#         eventCount += 1
#     lesson.append(value)

# print(f"Number of even values: {eventCount}")



# data = {"a": 1, "b": 2}
# data["c"] = 3
# # print(len(data), data.get("z", 0), "a" in data, 2 in data) -> 3 0 True False


# word_counter = {}
# sentances = input("Enter a sentance: ")
# for word in sentance.split():
#     clean_word = word.lower()
#     word_counter[clean_word.lower()] = word_counter.get(clean_word.lower(), 0) + 1

# for word, count in word_counter.items():
#     print(f"{word}: {count}")

# unique_number = [4,2,4,7,2,9,7]
# print("Unique numbers:", sorted(set(unique_number)))

# contact_book = {"Sanjay": "9176868337", "Livya": "9710482322"}
# given_name = input("Enter name to search: ")
# if given_name in contact_book:
#     print(f"{given_name}'s contact number is: {contact_book[given_name]}")
# else:
#     print("Not found")


# print([x * x for x in range(1, 6)]) -> [1, 4, 9, 16, 25]
# print([x for x in range(10) if x % 3 == 0]) -> [0, 3, 6, 9]
# print({w: len(w) for w in ["ai", "python"]}) -> {'ai': 2, 'python': 6}

even_nums = [x * x for x in range(1, 21) if x % 2 == 0]
print(even_nums)

words = ["data", "ai", "model", "ml", "network"]
longer_words = [w.upper() for w in words if len(w) > 3]
print(longer_words)

nums = [4, 7, 10, 3, 8, 15]
big_nums = len([x for x in nums if x > 5])
print(big_nums)

cube_map = {x: x ** 3 for x in range(1, 6)}
print(cube_map)