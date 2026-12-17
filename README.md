<div align="center">

# 🐍 Python Practice, Practicals & Animations

**A curated collection of Python fundamentals, pattern programs, college practicals, mini-games, and colorful `turtle` graphics.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Turtle Graphics](https://img.shields.io/badge/Graphics-Turtle-2E8B57?style=for-the-badge&logo=python&logoColor=white)](#1-turtle-animations-animation)
[![Programs](https://img.shields.io/badge/Scripts-31%20Active%20%2B%208%20Upcoming-orange?style=for-the-badge)](#repository-structure)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Dilkhush--30%2FPython-181717?style=for-the-badge&logo=github)](https://github.com/Dilkhush-30/Python)

</div>

---

## ✨ Highlights

- 🎨 **Creative `turtle` Animations** — Animated galaxy with drifting stars, rainbow HSV geometric patterns, heart curves, and scenic animations.
- 🐍 **Classic Snake Game** — Interactive keyboard-controlled (`Up`, `Down`, `Left`, `Right`) Turtle Snake game with screen wrapping.
- 📐 **Logic & Pattern Mastery** — Star pyramids, diamonds, inverted number triangles, string growth patterns, primes, factorials, and matrix addition.
- 🛠️ **Utility & API Experiments** — Formatted terminal tables (`prettytable`), calendar generation, and geolocation/phone lookup experiments.

---

## 📂 Repository Structure

```text
Python/
├── Animation/                  # 5 visual Turtle graphics & animation scripts
│   ├── Animation_1.py
│   ├── Animation_2.py
│   ├── Animation_3.py
│   ├── Animation_4.py
│   └── Animation_5.py
│
├── practical_question.py/      # 4 college practical assignment programs
│   ├── practical_question_1.py
│   ├── practical_question_2.py
│   ├── practical_question_3.py
│   └── practical_question_4.py
│
├── practice_question.py/       # 30 practice slots (22 solved, 23–30 upcoming)
│   ├── question_number_1.py ... question_number_22.py
│   └── question_number_23.py ... question_number_30.py  (placeholders)
│
└── README.md
```

---

## 🗂️ What's Inside

### 1. Turtle Animations (`Animation/`)

| File | Description | Highlights |
| :--- | :--- | :--- |
| [`Animation_1.py`](Animation/Animation_1.py) | **Heart Curve Art** | Plots parametric heart coordinates with `math` & `turtle` |
| [`Animation_2.py`](Animation/Animation_2.py) | **Spiral Circle Loop** | Yellow geometric spiral curve on a black canvas |
| [`Animation_3.py`](Animation/Animation_3.py) | **Rainbow Geometric Spiro** | Uses `colorsys.hsv_to_rgb` for smooth rainbow color transitions |
| [`Animation_4.py`](Animation/Animation_4.py) | **Animated Galaxy** | Multi-color spiral galaxy with 60 continuously drifting stars |
| [`Animation_5.py`](Animation/Animation_5.py) | **Cute Animal Scene** | Moving green turtle across a sunlit sky-blue landscape |

---

### 2. Practical Questions (`practical_question.py/`)

| File | Topic | What It Does |
| :--- | :--- | :--- |
| [`practical_question_1.py`](practical_question.py/practical_question_1.py) | Harmonic Series | Computes the decimal sum $1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$ |
| [`practical_question_2.py`](practical_question.py/practical_question_2.py) | Harmonic Series (Compact) | Streamlined prompt version of the harmonic series sum |
| [`practical_question_3.py`](practical_question.py/practical_question_3.py) | Matrix Addition | Adds two $3 \times 3$ matrices using nested `for` loops |
| [`practical_question_4.py`](practical_question.py/practical_question_4.py) | Palindrome Checker | Checks whether a user-entered string reads the same backwards |

---

### 3. Practice Questions (`practice_question.py/`)

<details>
<summary><b>🔢 Core Python & Math Programs (6 scripts)</b></summary>

| File | Description |
| :--- | :--- |
| [`question_number_1.py`](practice_question.py/question_number_1.py) | Prints the multiplication table (1–10) of a given number |
| [`question_number_3.py`](practice_question.py/question_number_3.py) | Prints prime numbers from 1 to 500 |
| [`question_number_4.py`](practice_question.py/question_number_4.py) | Finds all factors of a user-provided number |
| [`question_number_5.py`](practice_question.py/question_number_5.py) | Calculates the factorial of a number using iteration |
| [`question_number_6.py`](practice_question.py/question_number_6.py) | Checks if a given input is a palindrome |
| [`question_number_20.py`](practice_question.py/question_number_20.py) | Displays a formatted monthly calendar using `calendar` |

</details>

<details>
<summary><b>⭐ Star, Number & String Patterns (11 scripts)</b></summary>

| File | Pattern Output |
| :--- | :--- |
| [`question_number_2.py`](practice_question.py/question_number_2.py) | Centered star pyramid (`*`) |
| [`question_number_10.py`](practice_question.py/question_number_10.py) | Repeating row-number triangle (`1`, `2 2`, ..., `5 5 5 5 5`) |
| [`question_number_11.py`](practice_question.py/question_number_11.py) | Inverted `1`s triangle |
| [`question_number_12.py`](practice_question.py/question_number_12.py) | Right-angled star triangle (nested loops) |
| [`question_number_13.py`](practice_question.py/question_number_13.py) | Right-angled star triangle (string multiplication) |
| [`question_number_14.py`](practice_question.py/question_number_14.py) | Inverted star triangle |
| [`question_number_15.py`](practice_question.py/question_number_15.py) | Inverted centered star pyramid |
| [`question_number_16.py`](practice_question.py/question_number_16.py) | Multiplication triangle (`i * j`) |
| [`question_number_17.py`](practice_question.py/question_number_17.py) | Reverse countdown number triangle (`5 4 3 2 1` → `1`) |
| [`question_number_18.py`](practice_question.py/question_number_18.py) | Progressive word pyramid (`P` → `Python`) |
| [`question_number_19.py`](practice_question.py/question_number_19.py) | Half-diamond sideways star pyramid |

</details>

<details>
<summary><b>🎮 Games, Graphics & External Library Demos (5 scripts)</b></summary>

| File | Description | Dependencies |
| :--- | :--- | :--- |
| [`question_number_7.py`](practice_question.py/question_number_7.py) | Phone number carrier lookup & interactive HTML map (`location.html`) | `phonenumbers`, `opencage`, `folium` *(requires OpenCage API key)* |
| [`question_number_8.py`](practice_question.py/question_number_8.py) | Parametric red heart curve drawn with `turtle` | Standard Library (`math`, `turtle`) |
| [`question_number_9.py`](practice_question.py/question_number_9.py) | **Snake Game** controlled with arrow keys | Standard Library (`turtle`, `random`) |
| [`question_number_21.py`](practice_question.py/question_number_21.py) | Displays a neat student marks table in the terminal | `prettytable` |
| [`question_number_22.py`](practice_question.py/question_number_22.py) | IP geolocation sender & phone validation API template | `geocoder`, `requests` *(requires endpoint/API key)* |

</details>

> **Note:** `question_number_23.py` through `question_number_30.py` are empty placeholder files reserved for upcoming practice problems.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Dilkhush-30/Python.git
cd Python
```

### 2. Run Any Standard-Library Script

Most scripts (including all animations, practicals, pattern programs, and the Snake Game) require **zero external packages**—just Python 3 with `tkinter`/`turtle` support:

```bash
# Run an animation
python Animation/Animation_4.py

# Play the Snake Game
python practice_question.py/question_number_9.py

# Run a practical question
python practical_question.py/practical_question_3.py
```

### 3. Optional Packages (for Specific Utility Scripts)

If you want to run `question_number_7.py`, `question_number_21.py`, or `question_number_22.py`, install the extra packages they import:

```bash
pip install prettytable phonenumbers opencage folium geocoder requests
```

> Some scripts (`question_number_7.py`, `question_number_22.py`) contain placeholder API keys/URLs (`"your key"`, `"YOUR_API_KEY"`, `"https://your-server.com/location"`) that you'll need to replace with your own credentials before running.

---

## 🧰 Built With

- **Language:** Python 3
- **Standard Library:** `turtle`, `math`, `random`, `colorsys`, `calendar`, `time`
- **Third-Party Libraries (select demos):** `prettytable`, `phonenumbers`, `opencage`, `folium`, `geocoder`, `requests`

---

<div align="center">

Made with ❤️ while learning & practicing Python by **[Dilkhush-30](https://github.com/Dilkhush-30)**

</div>
