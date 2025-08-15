# Emoticon Converter

**Goal:** Write a Python program that takes text from the user and replaces:
- `:)` with 🙂 (slightly smiling face)
- `:(` with 🙁 (slightly frowning face)  
All other text should remain unchanged.

---

## Files in this folder
- `README.md` — this instructions file  
- `emoticon_converter.py` — starter file where you will write your code  
- `test.py` — automated tests for checking your solution

---

## Requirements
1. In `emoticon_converter.py`, implement a function `convert(text)` that:
   - Takes a string (`text`) as input.
   - Returns a new string with:
     - All `:)` replaced by 🙂
     - All `:(` replaced by 🙁
     - Everything else unchanged.
2. In the same file, implement a `main()` function that:
   - Prompts the user for input.
   - Calls `convert()` on the user’s input.
   - Prints the result.
3. Call `main()` at the bottom of the file so the program runs when executed.

---

## Starter file
`emoticon_converter.py` already contains this structure:

```python
def main():
    pass

def convert(text):
    pass

if name == "main":
    main()
```


Your task is to replace each `pass` with your code that follows the requirements.

---

## Hints
- `input()` returns a string.
- Strings have a `.replace(old, new)` method that can replace all occurrences of `old` with `new`.
- You can copy and paste 🙂 and 🙁 directly into your code as strings.
- Official documentation:  
  - `input`: https://docs.python.org/3/library/functions.html#input  
  - String methods: https://docs.python.org/3/library/stdtypes.html#string-methods

---

## Example
```bash
$ python emoticon_converter.py
hello :)
hello 🙂
$ python emoticon_converter.py
goodbye :(
goodbye 🙁
$ python emoticon_converter.py
Hello :) Goodbye :(
Hello 🙂 Goodbye 🙁
```

---

## How to test manually
In your terminal, inside the `emoticon_converter` folder:

1. Run `python emoticon_converter.py`.  
   Type: `Hello :)` → Press Enter.  
   **Expected:** `Hello 🙂`

2. Run `python emoticon_converter.py`.  
   Type: `Goodbye :(` → Press Enter.  
   **Expected:** `Goodbye 🙁`

3. Run `python emoticon_converter.py`.  
   Type: `Hello :) Goodbye :(` → Press Enter.  
   **Expected:** `Hello 🙂 Goodbye 🙁`

---

## How to run automated tests
From inside the `emoticon_converter` folder, run:
```bash
$ python test.py
```

- If your program is correct, all tests will show **green PASS**.
- If something is wrong, the failing test(s) will show in **red** with details about what was expected and what was received.
