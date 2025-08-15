# Mass to Energy

**Goal:** Write a Python program that prompts the user for a mass in kilograms (integer) and outputs the equivalent amount of energy in Joules, using the formula:

```
E = m * c^2
```

Where:
- `E` is energy in Joules.
- `m` is mass in kilograms.
- `c` is the speed of light, approximately **300000000 meters per second**.

---

## Files in this folder
- `README.md` — this instructions file  
- `mass_to_energy.py` — starter file where you will write your code  
- `test.py` — automated tests for checking your solution

---

## Requirements
1. Prompt the user for mass as an integer (kilograms).
2. Calculate energy in Joules using the formula above.
3. Output the result as an integer.
4. Use the value `300000000` for the speed of light.

---

## Starter file
`mass_to_energy.py` already contains this structure:

```python
def main():
    pass

if name == "main":
    main()
```


Your task is to replace `pass` with your code that follows the requirements.

---

## Hints
- `input()` returns a string — you’ll need to convert it to an integer with `int()`.
- Multiplication in Python uses `*`, and exponentiation uses `**`.
- Official documentation:  
  - `input`: https://docs.python.org/3/library/functions.html#input  
  - `int`: https://docs.python.org/3/library/functions.html#int

---

## Example
```bash
$ python mass_to_energy.py
m: 50
4500000000000000000
```


---

## How to test manually
In your terminal, inside the `mass_to_energy` folder:

1. Run `python mass_to_energy.py`.  
   Type: `1` → Press Enter.  
   **Expected:** `90000000000000000`

2. Run `python mass_to_energy.py`.  
   Type: `14` → Press Enter.  
   **Expected:** `1260000000000000000`

3. Run `python mass_to_energy.py`.  
   Type: `50` → Press Enter.  
   **Expected:** `4500000000000000000`

---

## How to run automated tests
From inside the `mass_to_energy` folder, run:

```bash
$ python test.py
```


- If your program is correct, all tests will show **green PASS**.
- If something is wrong, the failing test(s) will show in **red** with details about what was expected and what was received.
