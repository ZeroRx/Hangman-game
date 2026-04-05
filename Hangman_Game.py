import random

# Step 1: Predefined word list
words = ["python", "apple", "tiger", "chair", "robot"]

# Step 2: Select a random word
word = random.choice(words)
guessed_letters = []
attempts = 6

# Step 3: Create display (underscores)
display = ["_"] * len(word)

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.\n")

# Step 4: Game loop
while attempts > 0 and "_" in display:
    print("Word:", " ".join(display))
    print("Attempts left:", attempts)
    
    guess = input("Enter a letter: ").lower()
    
    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Enter a single valid letter.\n")
        continue
    
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue
    
    guessed_letters.append(guess)
    
    # Check guess
    if guess in word:
        print("✅ Correct guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("❌ Wrong guess!\n")
        attempts -= 1

# Step 5: Result
if "_" not in display:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)