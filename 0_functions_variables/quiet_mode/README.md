# Quiet Mode

**Goal:** Write a Python program that takes text from the user and repeats it back in all lowercase letters.  
Punctuation, numbers, and spaces should remain exactly the same.

---

## Files in this folder
- `README.md` — this instructions file  
- `quiet_mode.py` — starter file where you will write your code  
- `test.py` — automated tests for checking your solution

---

## Requirements
1. Open `quiet_mode.py` and complete the `main()` function.
2. Prompt the user for a line of text.
3. Convert that text entirely to lowercase.
4. Print the result exactly (do not remove or alter spaces, punctuation, or numbers).

---

## Starter file
`quiet_mode.py` already contains this structure:
```python
def main():
    pass

if name == "main":
    main()
```

Your task is to replace `pass` inside `main()` with your code that follows the requirements.

---

## Hints
- `input()` returns a string (text from the user).
- Strings in Python have methods that return transformed versions.
- Official documentation:  
  - `input`: https://docs.python.org/3/library/functions.html#input  
  - String methods: https://docs.python.org/3/library/stdtypes.html#string-methods

---

## Example
```bash
$ python quiet_mode.py
HELLO, WORLD
hello, world
```

---

## How to test manually
In your terminal, inside the `quiet_mode` folder:

1. Run `python quiet_mode.py`.  
   Type: `HELLO` → Press Enter.  
   **Expected:** `hello`

2. Run `python quiet_mode.py`.  
   Type: `THIS IS PYTHON` → Press Enter.  
   **Expected:** `this is python`

3. Run `python quiet_mode.py`.  
   Type: `2025` → Press Enter.  
   **Expected:** `2025` (numbers remain unchanged)

---

## How to run automated tests
From inside the `quiet_mode` folder, run:
```bash
$ python test.py
```

- If your program is correct, all tests will show **green PASS**.
- If something is wrong, the failing test(s) will show in **red** with details about what was expected and what was received.
