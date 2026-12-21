import random
points = 0
def add_points():
    global points
    points += 1

def minus_points():
    global points
    points -= 1

def display_points():
    print("The score is {}".format(points))

def hangman():
    words = ["playstation","gorilla","electronics","speaker","airfryer","microwave","chandelier","encyclopedia","dinosaur","acceleration"]
    
    word_to_guess = random.choice(words)
    placeholder = ["_"]*len(word_to_guess)
    
    max_tries = 5
    tries = 0
    letters_guessed = []
    print("welcome to the hangman game!!! guess 1 letter at a time")
    print("word: {}".format(" ".join(placeholder)))

    while tries < max_tries and "_" in placeholder:
        guess = input("\nEnter your guess here: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a valid letter")
            continue
 
        if guess in letters_guessed:
            print("you have already guessed this letter")
            continue

        letters_guessed.append(guess)

        if guess in word_to_guess:
            print("Great guess! {} is there in the word".format(guess))
            add_points()
            display_points()
            for i in range(len(word_to_guess)):
                if word_to_guess[i] == guess:
                    placeholder[i] = guess
        
        else:
            tries += 1
            minus_points()
            print("Wrong guess! there are {} guesses remaining".format(max_tries-tries))
            display_points()
        
        print("word: {}".format(" ".join(placeholder)))
    
    if "_" not in placeholder:
        print("You win congratulations, the word was {}".format(word_to_guess))
    else:
        print("Oops you lost, the word was {}".format(word_to_guess))
hangman()
display_points()