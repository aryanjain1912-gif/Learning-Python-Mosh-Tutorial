secret_number = 9
guess_limit = 3

guess_count = 0
while guess_count < 3:
    guess_count += 1
    guess = int(input("Guess? "))
    if guess == secret_number:
        print("You won!")
        break
else:
    print("You LOse!")
