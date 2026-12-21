square = []
for x in range(1, 11):
    square.append(x * x)

square1 = [x * x for x in range(1, 6)]
print(square1)
print(square)

evenns = [x for x in range(1,11) if x % 2 == 0]
long_words = [w.lower() for w in ["ai", "ml", "python", "kotlin"] if len(w) > 2]
print(long_words)
print(evenns)

dic_comp = {x: len(x) for x in ["ai", "ml", "python", "kotlin"]}
print(dic_comp)

nums = [3, 6, 9, 12, 28]
even_count = len([x for x in nums if x % 2 == 0])
print(f"Number of even numbers in {nums} is: {even_count}")