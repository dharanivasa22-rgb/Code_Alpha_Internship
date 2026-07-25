import random
# Read words from the file
with open("words.txt", "r") as file:
    words = file.read().splitlines()

print("===================================")
print("       WELCOME TO HANGMAN GAME")
print("===================================")

play_again = "yes"
while play_again == "yes":
    # Choose a random word
    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_guesses = 6

    while wrong_guesses < max_guesses:
        # Display the word
        display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        print("\nWord:", display)
        print("Wrong guesses left:", max_guesses - wrong_guesses)
        if guessed_letters:
            print("Guessed letters:", ", ".join(guessed_letters))
        # Check if player has guessed the word
        if "_" not in display:
            print("\n🎉 Congratulations!")
            print("You guessed the word:", secret_word)
            break
        # Take input
        guess = input("Enter a letter: ").lower().strip()
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue
        # Check repeated guess
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.append(guess)
        # Check if guess is correct
        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            wrong_guesses += 1
    # If player loses
    if wrong_guesses == max_guesses:
        print("\n===================================")
        print("Game Over!")
        print("The secret word was:", secret_word)
        print("===================================")
    # Ask to play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
print("\nThank you for playing Hangman!")