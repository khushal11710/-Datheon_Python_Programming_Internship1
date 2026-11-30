import random

# List of English words
WORDS = [
    "python", "computer", "programming", "developer",
    "keyboard", "internet", "software", "database",
    "technology", "algorithm", "education", "science"
]

# Hangman ASCII stages (6 incorrect attempts)
HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]


def display_game(secret_word, guessed_letters, wrong_attempts):
    """Display the current game status."""

    print(HANGMAN_STAGES[wrong_attempts])

    print("\nWord: ", end="")

    for letter in secret_word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print("\n")

    print("Guessed letters:", " ".join(sorted(guessed_letters)))
    print("Remaining attempts:", 6 - wrong_attempts)


def get_guess(guessed_letters):
    """Get and validate a single letter from the player."""

    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try another!")
        else:
            return guess


def play_hangman():
    """Main function to run the Hangman game."""

    secret_word = random.choice(WORDS)

    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 6

    print("\n================================")
    print("       HANGMAN WORD GAME")
    print("================================")
    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.\n")

    while wrong_attempts < max_attempts:

        display_game(
            secret_word,
            guessed_letters,
            wrong_attempts
        )

        guess = get_guess(guessed_letters)

        guessed_letters.add(guess)

        if guess in secret_word:
            print("\nCorrect guess! Great job.")

        else:
            wrong_attempts += 1
            print("\nWrong guess! Try again.")

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\n================================")
            print("       CONGRATULATIONS!")
            print("================================")
            print("You guessed the word:", secret_word)
            print("You WON the game!")
            return

    # Losing condition
    print(HANGMAN_STAGES[max_attempts])

    print("\n================================")
    print("          GAME OVER!")
    print("================================")
    print("The correct word was:", secret_word)
    print("You LOST the game!")


def main():
    """Allow the player to play again."""

    while True:
        play_hangman()

        choice = input(
            "\nDo you want to play again? (yes/no): "
        ).strip().lower()

        if choice not in ("yes", "y"):
            print("\nThank you for playing Hangman!")
            print("Goodbye!")
            break


# Program execution starts here
if __name__ == "__main__":
    main()