# Challenge: Check if the Guess Is Correct
# Add interactivity so a player
# can either a) skip the word and get the correct answer or b) guess the word and find out if they're correct.

# 1. Prompt the player for input and give them two options: type a guess or type 'skip' to skip the word. 
# 2. Use string methods to clean the player's guess and improve the display: 
#    - We want to be as forgiving as we can with the player's guess. Clean the player's guess so that capitalization and white space don't matter when comparing to the correct answer.  
#    - Display the scrambled word in all caps so it stands out on screen.
# 3. Use if/elif/else to handle three cases:
#    - Player types "skip": Skipped! The word was 'apple'.
#    - Player's guess is correct: ✅ Correct!
#    - Player's guess is incorrect: ❌ Sorry, the word was 'apple'.

import random

# words = ["abbreviation", "extensible", "mitosis", "photosynthesis", "algorithm", "polymorphism", "inheritance", "encapsulation", "abstraction", "recursion"]

word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
]
guess_word = random.choice(word_bank)

word, hint = guess_word


letters = list(word)

random.shuffle(letters)

scrambled_word = "".join(letters).upper()

print(f"Scrambled word: {scrambled_word}")



guess = str(input("Guess the word or type 'skip' to skip, or type 'hint' to get a hint: ")).strip().lower()

print(f"Your guess: {guess}")

if guess == "hint":
    print(f"hint: {hint}")
guess = str(input ("Guess the word or type 'skip' to skip: ")).strip().lower()

if guess == "skip":
    print(f"Skipped! The word was '{word}'.")
elif guess == word:
    print("✅ Correct!")
else:
    print(f"❌ Sorry, the word was '{word}'.")




# tuples are immutable, meaning they cannot be changed after they are created.
# you access it as you acces lists, using the index of the element you want to access.

me = ("Sam", "Olalekan", 23, "software engineer", "meta", "united kingdom")

firstname, lastname, age, profession, company, country = me
    
print (f"my name is {firstname} {lastname}, i am {age} years old and i work as a {profession}, i work for {company}, in the {country}")

