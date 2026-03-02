# ♀ Women in STEM — Hangman Game

A terminal-based Hangman game that celebrates **women who changed the world**. Every word is the name of a real female scientist, mathematician, engineer, or astronaut — and each round ends with a fun fact about her.

## 🎮 Demo

```
  ╔══════════════════════════════════════════════════════╗
  ║        ♀   W O M E N   I N   S T E M   ♀            ║
  ║                   H A N G M A N                      ║
  ║    Guess the names of women who changed the world    ║
  ╚══════════════════════════════════════════════════════╝

  Difficulty: MEDIUM   Category: Physicist   Lives left: 4

       ┌─────┐
       │     │
       O     │
      /│\    │
      /      │
             │
    ══════════════

  _ E I T N E R

  Guessed: A E I N R T

  ✦ Did you know?
  Lise Meitner co-discovered nuclear fission but was excluded
  from the Nobel Prize. Element 109 Meitnerium is named in her honor.
```

## ✨ Features

- **24 pioneering women** across Easy, Medium, and Hard difficulty
- **Fun fact** revealed after every round — win or lose
- **Colorful terminal UI** using colorama (green = correct, red = wrong)
- **Score system** — base points per difficulty + bonus for lives remaining
- **Win/Loss tracker** across rounds in the same session
- **OOP design** — `WordBank`, `Player`, and `HangmanGame` classes

## 🚀 Setup & Run

```bash
pip install colorama

python hangman.py
```

## 📁 Structure

```
hangman/
└── hangman.py    # Everything in one clean file
                  #   WordBank  — stores all words + facts
                  #   Player    — tracks name, score, W/L
                  #   HangmanGame — game logic, display, input
```

## 🏆 Scoring

| Difficulty | Base Points | Lives Remaining Bonus |
|------------|-------------|----------------------|
| Easy       | 10 pts      | +5 per life left     |
| Medium     | 20 pts      | +5 per life left     |
| Hard       | 35 pts      | +5 per life left     |

## 👩‍🔬 Women Featured

**Easy** — Marie Curie, Ada Lovelace, Rosalind Franklin, Katherine Johnson, Jane Goodall, Sally Ride, Hedy Lamarr

**Medium** — Emmy Noether, Barbara McClintock, Grace Hopper, Lise Meitner, Mae Jemison, Hypatia, Elizabeth Blackwell

**Hard** — Sofia Kovalevskaya, Rosalyn Yalow, Annie Jump Cannon, Henrietta Leavitt, Chien-Shiung Wu, Mary Anning, Vera Rubin, Ingrid Daubechies

---

*Built with Python · Inspired by the women who built our world*
