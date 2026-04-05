# Hangman-game
# 🎮 Hangman Game (Python)

## 📌 Project Overview

This is a simple **text-based Hangman game** built using Python.
The player has to guess a hidden word one letter at a time within a limited number of attempts.

---

## 🎯 Objective

* Guess the correct word before running out of attempts.
* Each wrong guess reduces the remaining attempts.
* The game ends when:

  * The word is guessed correctly ✅
  * Attempts reach zero ❌

---

## ⚙️ Features

* Uses a **predefined list of words**
* Random word selection using `random`
* Maximum **6 incorrect attempts**
* Displays progress using underscores (`_`)
* Prevents duplicate and invalid inputs
* Simple console-based interaction

---

## 🧠 Concepts Used

* Python `random` module
* `while` loop
* `if-else` conditions
* Lists & Strings
* Input validation

---

## ▶️ How to Run

1. Make sure Python is installed
2. Clone the repository:

   ```bash
   git clone https://github.com/your-username/hangman-game.git
   ```
3. Navigate to the project folder:

   ```bash
   cd hangman-game
   ```
4. Run the script:

   ```bash
   python hangman.py
   ```

---

## 🎮 Gameplay Example

```
Word: _ _ _ _ _
Attempts left: 6
Enter a letter: a
❌ Wrong guess!

Word: _ _ _ _ _
Attempts left: 5
Enter a letter: p
✅ Correct guess!
```

---

## 📁 Project Structure

```
hangman-game/
│── hangman.py
│── README.md
```

---

## 🚀 Future Improvements

* Add difficulty levels (Easy/Medium/Hard)
* Include graphical Hangman drawing
* Load words from external file or API
* Add scoring system

---

## 🤝 Contribution

Feel free to fork this repo and improve the game!

---

## 📜 License

This project is open-source and free to use.
