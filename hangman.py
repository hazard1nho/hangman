HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


def play(secret_word: str):
    secret_word = secret_word.lower()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("Welcome to Hangman!")

    while True:
        print(HANGMAN_PICS[wrong_guesses])
        # aktueller Wortzustand
        display = "".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print(f"Word: {display}")

        # prüfen ob gewonnen
        if "_" not in display:
            print("You win! 🎉")
            break

        # Eingabe
        guess = input("Guess a letter: ").lower()

        # einfache Validierung
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        # check guess
        if guess in secret_word:
            guessed_letters.add(guess)
            print("Correct!")
        else:
            wrong_guesses += 1
            print("Wrong!")
            print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")

        # verlieren
        if wrong_guesses >= max_wrong:
            print(f"You lose! The word was: {secret_word}")
            break


if __name__ == "__main__":
    word = input("Enter the word to guess (no one else should see this): ")
    play(word.strip())

