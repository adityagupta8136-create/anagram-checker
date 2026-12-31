# Anagram Checker

A simple Python CLI program that checks whether two input strings are anagrams by comparing their sorted character sequences.

**Author:** Aditya Gupta

---

## Features

- Prompts the user to enter two strings interactively.
- Compares the sorted character lists of both strings to determine whether they are anagrams.
- Zero external dependencies (Python standard library only).

---

## Project Structure

```text
anagram-checker/
├── anagram_checker.py   # Main Python script
├── README.md            # Project overview and usage instructions
├── PROJECT_REPORT.pdf   # Formatted PDF project report
└── .gitignore           # Standard Python ignore rules
```

---

## How It Works

Two strings are anagrams if they contain the exact same characters in the exact same frequencies. `CheckAnagram(str1, str2)` sorts both strings using Python's built-in `sorted()` function and checks equality (`sorted(str1) == sorted(str2)`).

---

## Requirements

- Python 3.x

---

## Usage

```bash
python3 anagram_checker.py
```

### Sample Test Runs

| First String | Second String | Output |
| :--- | :--- | :--- |
| `listen` | `silent` | `the strings are: Anagram` |
| `hello` | `world` | `the strings are: Not Anagram` |
| `Listen` | `silent` | `the strings are: Not Anagram` |

---

## Notes & Limitations

- Comparison is **case-sensitive** and **whitespace/punctuation-sensitive** (e.g., `Listen` vs `silent` returns `Not Anagram`).
- Uses a module-level `global result` variable instead of returning a boolean/string directly from `CheckAnagram()`.

---

## Author

**Aditya Gupta**
GitHub: [@adityagupta8136-create](https://github.com/adityagupta8136-create)
