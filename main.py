import random
from hang_words import word_list
from hang_art import logo,stages
lives = 6
print(logo)
chosen_word = random.choice(word_list)
placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Word to guess: " + placeholder)
game_over = False
correct_letters = []
while not game_over:
    print(f"Total life left is {lives}/6")
    guess = input("Guess a letter: ").lower()
    if guess in correct_letters:
        print(f"The letter {guess} is already guessed ")
    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print("Word to guess: " + display)

    if guess not in chosen_word:
        lives -= 1
        print(f"The letter {guess} not guessed right, You lose a life")
        if lives == 0:
            print(stages[lives])
            print(f"The correct word is {chosen_word},Better luck next time")
            break
    if "_" not in display:
        game_over = True
        print(f"You gussed the right word :{chosen_word}")
    print(stages[lives])
