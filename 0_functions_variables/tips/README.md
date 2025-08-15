# Tips

**Goal:** Write a Python program that calculates a restaurant tip based on the cost of the meal and the tip percentage.

---

## Files in this folder
- `README.md` — this instructions file  
- `tips.py` — starter file where you will write your code  
- `test.py` — automated tests for checking your solution

---

## Requirements
1. Implement a `main()` function that:
   - Prompts the user for the cost of the meal (formatted as `$##.##`).
   - Prompts the user for the tip percentage (formatted as `##%`).
   - Uses helper functions to convert these inputs to floats.
   - Calculates the tip amount.
   - Prints the tip amount with **two decimal places** in the format:
     ```
     Leave $X.XX
     ```
2. Implement a function `dollars_to_float(d)` that:
   - Accepts a string like `$50.00`.
   - Removes the leading `$`.
   - Returns the amount as a `float`.
3. Implement a function `percent_to_float(p)` that:
   - Accepts a string like `15%`.
   - Removes the trailing `%`.
   - Returns the percentage as a `float` (e.g., `0.15`).

---

## Starter file
`tips.py` already contains this structure:

```python
def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    pass

def percent_to_float(p):
    pass

if name == "main":
    main()
```


Your task is to replace each `pass` with your code that follows the requirements.

---

## Hints
- `input()` returns a string.
- `float()` can convert a string to a floating-point number.
- String methods like `.replace(old, new)` can help remove `$` and `%`.
- Official documentation:  
  - `float`: https://docs.python.org/3/library/functions.html#float  
  - String methods: https://docs.python.org/3/library/stdtypes.html#string-methods

---

## Example
```bash
$ python tips.py
How much was the meal? $50.00
What percentage would you like to tip? 15%
Leave $7.50
```

---

## How to test manually
In your terminal, inside the `tips` folder:

1. Run `python tips.py`.  
   Type: `$50.00` → Press Enter.  
   Type: `15%` → Press Enter.  
   **Expected:** `Leave $7.50`

2. Run `python tips.py`.  
   Type: `$100.00` → Press Enter.  
   Type: `18%` → Press Enter.  
   **Expected:** `Leave $18.00`

3. Run `python tips.py`.  
   Type: `$15.00` → Press Enter.  
   Type: `25%` → Press Enter.  
   **Expected:** `Leave $3.75`

---

## How to run automated tests
From inside the `tips` folder, run:
```bash
$ python test.py
```

- If your program is correct, all tests will show **green PASS**.
- If something is wrong, the failing test(s) will show in **red** with details about what was expected and what was received.
