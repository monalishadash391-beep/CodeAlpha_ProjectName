import random

# List of predefined words
word_list = ["apple", "tiger", "school", "python", "banana"]

# Select a random word
secret_word = random.choice(word_list)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("=== Welcome to Hangman Game ===")
print("Guess the word one letter at a time!")

while wrong_guesses < max_guesses:

    # Display current word progress
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if word completed
    if "_" not in display:
        print("Congratulations! You guessed the word:", secret_word)
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Check input length
    if len(guess) != 1:
        print("Please enter only one letter.")

    elif guess in guessed_letters:
        print("You already guessed that letter.")

    elif guess in secret_word:
        guessed_letters.append(guess)
        print("Correct!")

    else:
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_guesses - wrong_guesses)

# Game over condition
if wrong_guesses == max_guesses:
    print("\nGame Over!")
    print("The word was:", secret_word)