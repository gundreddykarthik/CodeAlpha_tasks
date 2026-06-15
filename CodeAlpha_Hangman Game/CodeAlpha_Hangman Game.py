import random

# List of words
words = ["hello", "tiger", "code", "learn", "world"]

# Choose a random word
word = random.choice(words)

# Create blanks
display = ["_"] * len(word)

attempts = 6
guessed_letters = []

print("==== Welcome to Hangman!====")
print("Rules: Guess one letter at a time.")
print()

while attempts > 0 and "_" in display:

    # Show current word status
    print("Word:", " ".join(display))
    print("Guessed Letters:", guessed_letters)
    print("Attempts Left:", attempts)

    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print(" Enter only one alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print(" You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print(" Correct!\n")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print(" Wrong Guess!\n")

# Result
if "_" not in display:
    print(" Congratulations! You guessed the word:", word)
else:
    print(" Game Over!")
    print("The word was:", word)