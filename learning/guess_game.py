secretNo = 22
maxAttempt = 5
while maxAttempt > 0:
    command = int(input("Guess the secret number: "))
    if command == secretNo:
        print("Awesome! you guessed the secret number")
        break
    elif command in range(20, 25):
        print("Your guess is Too high!")
    else:
        print("Your guess is Too low!")
    maxAttempt = maxAttempt - 1
if maxAttempt == 0:
    print(f"Game over! The secret number is {secretNo}")
