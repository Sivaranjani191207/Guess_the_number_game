import random
print("Welcome to Guess the Number Game!")
def get_guess():
    while True:
        try:
            guess = int(input(f"Guess a number between 1 and {maximum}: "))
            if guess < 1 or guess > maximum:
                print(f"Please enter a number between 1 and {maximum}.")
            else:
                return guess
        except ValueError:
            print("Please enter a valid number.")

def guess_number():
    global score , total_games, games_won
    total_games += 1
    guess = get_guess()
    attempts = 1
    while guess != number and attempts < max_attempts:
        if guess > number:
            print("Too high! Try a lower number.")
            score = score - 10
        elif guess < number:
            print("Too low! Try a higher number.")
            score = score - 10
        guess = get_guess()
        attempts += 1
        if guess!= number and attempts < max_attempts:
            print(f"You have {max_attempts - attempts} attempts left.")
    if guess == number:
        print(f"Congratulations! You guessed the correct number in {attempts} attempts.")
        games_won += 1
        remaining_attempts = max_attempts - attempts
        score += remaining_attempts * 10    
        print(f"Bonus points for remaining attempts: {remaining_attempts * 10}  ")
    else:
        print(f"Sorry! You've used all your attempts. The correct number was {number}.")
    print(f"Your final score is: {score}")
total_games = 0
games_won = 0   
while True:
    print("Select Difficulty:")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-500)")
    print("4. Total games played")
    print("5. Games_won")
    print("6. Exit")
    try: 
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
    if choice == 1:
        maximum = 50
        max_attempts = 10
        score = 100
    elif choice == 2:
        maximum = 100
        max_attempts = 8
        score = 200
    elif choice == 3:
        maximum = 500
        max_attempts = 6
        score = 300
    elif choice == 4:
        print(f"Total games played: {total_games}")
    elif choice == 5:
        print(f"Games won: {games_won}")
    elif choice == 6:
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice. Please enter a valid option.")
    if choice in (1, 2, 3):
       number = random.randint(1, maximum)
       guess_number()
