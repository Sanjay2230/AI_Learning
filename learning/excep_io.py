import csv
# try, except(catch)
try:
    n = int(input("Enter the number: "))
    print(10/n)
except ValueError:
    print("Entered value is not a number")
except ZeroDivisionError:
    print("Can't divide by zero")

# Read, write the file
with open("todo.txt", "w") as f:   # "w" = write (overwrites)
    f.write("Learn python\n")
    f.write("Build project\n")

with open("todo.txt", "a") as f:   # "a" = append
    f.write("Push to github\n")

with open("todo.txt", "r") as f:   # "r" = read
    for line in f:
        print(line.strip())        # strip = remove the trailing new line


#Read, write CSV file
with open("expenses.csv", "w", newline = "") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "Amount"])
    writer.writerow(["Sanjay", 22])

with open("expenses.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["Amount"])
