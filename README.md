# 🎯 Number Guessing Game (Python)

A fun and interactive command-line Number Guessing Game built using Python.
The player must guess a randomly generated number within a limited number of attempts based on the selected difficulty level.

---

## 🚀 Features

* 🎮 Three difficulty levels:

  * Easy (1–50, 10 attempts)
  * Medium (1–100, 7 attempts)
  * Hard (1–500, 5 attempts)
* 🔢 Random number generation using Python's `random` module
* 💡 Hint system:

  * "Too high"
  * "Too low"
* ⚠️ Input validation (handles non-numeric input)
* 🏁 Game over message with correct answer

---

## 🧠 How It Works

1. User selects a difficulty level: easy, medium, or hard
2. The program generates a random number within the selected range
3. User tries to guess the number within limited attempts
4. After each guess:

   * Program gives a hint (Too high / Too low)
5. Game ends when:

   * User guesses correctly 🎉
   * OR attempts run out 😢

---

## 🛠️ Technologies Used

* Python 3
* Built-in `random` module

---

## ▶️ How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/number-guessing-game.git
   ```

2. Navigate to the project folder:

   ```bash
   cd number-guessing-game
   ```

3. Run the script:

   ```bash
   python number_guessing.py
   ```

---

## 📌 Example Gameplay

```
Welcome to the Number Guessing Game!
Enter the difficulty level (easy, medium, hard):
medium

I have selected a number between 1 and 100.
Attempt 1: Enter your guess:
50
Too low! Try again.
```

---

## 💡 Future Improvements

* 🔁 Add replay option
* 📊 Add score tracking
* 🌐 Convert to web app using Flask

---

## 🤝 Contribution

Feel free to fork this project and improve it!
Pull requests are welcome.

---

## ⭐ Show your support

If you like this project, give it a ⭐ on GitHub!
