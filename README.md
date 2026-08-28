# 🎮 Snake, Water, Gun Game (Python Mini-Project)

A lightweight, terminal-based implementation of the classic **Snake, Water, Gun** game. Built using **Python** in **VS Code**, this mini-project pits a single player against a randomly generated computer choice to simulate the traditional "Rock, Paper, Scissors" dynamic.

---

## 📜 Game Rules & Logic

The game logic relies on three core entities interacting with each other using the keys `s` (Snake), `w` (Water), and `g` (Gun):

*   🐍 **Snake (s) vs. Water (w):** Snake drinks the water. **Snake wins.**
*   💧 **Water (w) vs. Gun (g):** Water douses/drowns the gun. **Water wins.**
*   🔫 **Gun (g) vs. Snake (s):** Gun shoots the snake. **Gun wins.**
*   ⚔️ **Same Choice:** If both you and the computer pick the same element, it results in a **Draw**.

---

## 🚀 Features

- **Randomized AI:** The computer choices are fully randomized using Python's built-in `random` module.
- **Shorthand Inputs:** Fast gameplay using single-character keys (`s`, `w`, `g`).
- **Instant Validation:** Immediate assessment and display of win, loss, or draw results right after entry.

---

## 🛠️ Built With

*   **IDE:** Visual Studio Code (VS Code)
*   **Language:** Python 3.x
*   **Modules:** `random` (Standard library, no external installations required)

---

## 🎮 How to Play & Run

### Prerequisites
Make sure you have **Python 3** installed on your system and the **Python extension** configured in VS Code.

### Running the Game in VS Code
1. **Clone or Download** this repository to your local machine.
2. Open the project folder inside **VS Code**.
3. Locate the main game script file (e.g., `main.py`).
4. Open the built-in VS Code Terminal (`Ctrl + \`` or `Cmd + \``).
5. Execute the script by typing:
   ```bash
   python main.py
   ```
6. Type `s`, `w`, or `g` when prompted by the terminal and hit **Enter** to see the outcome!

