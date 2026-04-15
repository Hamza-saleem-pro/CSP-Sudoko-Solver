# CSP Sudoku Solver

## 📌 Overview

This project implements a **Sudoku Solver using Constraint Satisfaction Problem (CSP)** techniques.

The solver uses:

* Backtracking Search
* Forward Checking
* AC-3 (Arc Consistency Algorithm)

It solves Sudoku puzzles of different difficulty levels.

---

## 📂 Project Files

* `solver.py` → Main Python code
* `easy.txt` → Easy Sudoku board
* `medium.txt` → Medium Sudoku board
* `hard.txt` → Hard Sudoku board
* `veryhard.txt` → Very Hard Sudoku board

---

## 🧠 Input Format

Each Sudoku file:

* Contains exactly **9 lines**
* Each line has **9 digits (0–9)**
* `0` represents an empty cell

Example:
004030050

---

## ▶️ How to Run

1. Open terminal in project folder
2. Run the program:

```bash
python solver.py
```

---

## 📊 Output

For each Sudoku board, the program will:

* Display the solved grid
* Show:

  * Number of BACKTRACK calls
  * Number of BACKTRACK failures

---

## 🧪 Techniques Used

### ✔ Backtracking

Tries values and backtracks if constraints fail.

### ✔ Forward Checking

Reduces future domain values after assignment.

### ✔ AC-3 Algorithm

Maintains consistency between variables by removing invalid values.

---

## 📈 Observations

* **Easy board:** Solved quickly with few backtracking calls
* **Medium board:** Moderate search required
* **Hard board:** More backtracking needed
* **Very Hard board:** Highest complexity, AC-3 helps reduce search

---

## 👤 Author

Muhammad Hamza Saleem

---

## 🔗 GitHub Repository

https://github.com/Hamza-saleem-pro/CSP-Sudoko-Solver.git
