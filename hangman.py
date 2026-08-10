import random
#Predefined word list
words=["python","hangman","programming","internship","codealpha"]
word=random.choice(words)
guessed=["_"]*len(word)
attempts=6
used_letters=[]

print("Welcome to Hangman!")
print("Guess the word :","".join(guessed))

while attempts>0 and "_" in guessed:
    guess=input("Enter a letter:").lower()

    if guess in used_letters:
        print("You alredy guessed thst letter.")
        continue

    used_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i]==guess:
                guessed[i]=guess
        print("Good guess!:"," ".join(guessed))
    else:
        attempts-=1
        print(f"Wrong guess! Attempts left: {attempts}")
    if "_" not in guessed:
        print("Congratulations! You guessed the word:",word)
    else:
        print("out of attempts!The word was:",word)