import random

# List of predefined words
words = ["apple", "banana", "orange", "grapes", "mango"]

# Choose a random word
secret_word = random.choice(words)

# Variables
guessed_letters = []
max_attempts = 6
attempts_left = max_attempts

print("🎮 Welcome to Hangman Game!")
print("Guess the word letter by letter.")
print("You have 6 incorrect guesses.\n")

# Create initial display
display_word = "_" * len(secret_word)

# Game loop
while attempts_left > 0 and "_" in display_word:
    print("Word:", " ".join(display_word))
    print("Attempts left:", attempts_left)
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # If guess is correct
    if guess in secret_word:
        new_display = ""
        for i in range(len(secret_word)):
            if secret_word[i] == guess or display_word[i] != "_":
                new_display += secret_word[i]
            else:
                new_display += "_"
        display_word = new_display
        print("✅ Correct guess!\n")
    else:
        attempts_left -= 1
        print("❌ Wrong guess!\n")

# Final result
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("💀 Game Over! The word was:", secret_word)
