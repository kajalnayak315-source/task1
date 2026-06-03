import random

words = ["apple", "tiger", "house", "python", "water"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

display = ["_"] * len(word)

print("Welcome to Hangman Game")

while wrong_guesses < max_wrong and "_" in display:
    print("\nWord:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_wrong - wrong_guesses)

if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)