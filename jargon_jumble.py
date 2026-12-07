import random

words = ["python", "jargon", "code" ]

word = random.choice(words)
print(f"Randomly selected word: {word}")

letters = list(word)
random.shuffle(letters)
print(f"Jumbled letters: {letters}")


players = ["Mara", "Devon", "Priya", "Leo"]

random.shuffle(players)
print(players)
