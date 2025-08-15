# Slow Talker

**Goal:** Write a Python program that takes text from the user and repeats it back, replacing **each space** with three periods (`...`).  
This simulates slowing down speech by adding pauses between words.

---

## Files in this folder
- `README.md` — this instructions file  
- `slow_talker.py` — starter file where you will write your code  
- `test.py` — automated tests for checking your solution  
---

## Requirements
1. Open `slow_talker.py` and complete the `main()` function.
2. Prompt the user for a line of text.
3. Replace **every** space character (`" "`) in the text with `...` (three periods).
4. Print the result exactly, without altering any other characters.

---

## Starter file
`slow_talker.py` already contains this structure:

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
- Strings in Python have methods that can replace one substring with another.
- Official documentation:  
  - `input`: https://docs.python.org/3/library/functions.html#input  
  - String methods: https://docs.python.org/3/library/stdtypes.html#string-methods

---

## Example
```bash
$ python slow_talker.py
This is Python.
This...is...Python.
```

---

## How to test manually
In your terminal, inside the `slow_talker` folder:

1. Run `python slow_talker.py`.  
   Type: `This is Python` → Press Enter.  
   **Expected:** `This...is...Python`

2. Run `python slow_talker.py`.  
   Type: `Let's implement a function` → Press Enter.  
   **Expected:** `Let's...implement...a...function`

3. Run `python slow_talker.py`.  
   Type: `Hi  there` (note the two spaces) → Press Enter.  
   **Expected:** `Hi......there` *(two spaces → six periods)*

---

## How to run automated tests
From inside the `slow_talker` folder, run:
```bash
$ python test.py
```

- If your program is correct, all tests will show **green PASS**.
- If something is wrong, the failing test(s) will show in **red** with details about what was expected and what was received.
