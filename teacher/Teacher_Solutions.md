# 🔑 Teacher Solutions — for Claude only (do NOT show him)

Reference answers for each task. **The student workbook deliberately does not contain these.** Your job is to guide him to write them himself — hints, questions, pointing at the wrong line — never handing over the finished code. Use these only so *you* know where he's heading and can spot what's off.

## Task 1
```python
print("Hello, I'm Alex and I'm learning Python!")
```
Any message he likes. Watch for: missing quote marks, missing brackets.

## Task 2
```python
first_number = 10
second_number = 5
print(first_number + second_number)
```
Watch for: quotes around the numbers (makes them text), printing the numbers instead of the sum.

## Task 3 — TRAP TASK (the `105` bug)
What he'll write first (the trap):
```python
first_number = input("Enter your first number: ")
second_number = input("Enter your second number: ")
print(first_number + second_number)
```
Typing 10 and 5 gives `105`, because `input()` returns **text**, so `+` glues the strings together instead of adding.

The fix — wrap each input in `int()`:
```python
first_number = int(input("Enter your first number: "))
second_number = int(input("Enter your second number: "))
print(first_number + second_number)
```
**Don't reveal this.** Ask: "What do you think `+` does to two words?" → "So is the computer treating 10 as a number or as text?" → nudge toward "we need to turn the text into a number." Let him get there.

## Task 4
```python
first_number = int(input("Enter your first number: "))
second_number = int(input("Enter your second number: "))
answer = first_number + second_number
print("The answer is", answer)
```
Multiply version: change `+` to `*`. The `print("The answer is", answer)` comma trick keeps it one line — but any working print is fine.

## Task 5 — has a second TRAP (divide by zero)
```python
first_number = int(input("Enter your first number: "))
operation = input("Choose +, -, * or / : ")
second_number = int(input("Enter your second number: "))

if operation == "+":
    answer = first_number + second_number
elif operation == "-":
    answer = first_number - second_number
elif operation == "*":
    answer = first_number * second_number
elif operation == "/":
    answer = first_number / second_number
else:
    answer = "I don't know that operation!"

print("The answer is", answer)
```
Dividing by 0 crashes with `ZeroDivisionError`. Let him hit it. Ask what the red text is telling him. The shield is Task 7 stretch goal 5. Common bugs: single `=` instead of `==`, missing colons, wrong indentation, forgetting to convert with `int()`.

## Task 6
```python
keep_going = "yes"

while keep_going == "yes":
    first_number = int(input("Enter your first number: "))
    operation = input("Choose +, -, * or / : ")
    second_number = int(input("Enter your second number: "))

    if operation == "+":
        answer = first_number + second_number
    elif operation == "-":
        answer = first_number - second_number
    elif operation == "*":
        answer = first_number * second_number
    elif operation == "/":
        answer = first_number / second_number
    else:
        answer = "I don't know that operation!"

    print("The answer is", answer)

    keep_going = input("Do another? Type yes or no: ")

print("Thanks for using my calculator! 👋")
```
Biggest hurdle: indenting the whole Task 5 block one level to sit inside the loop. Watch for an infinite loop if he forgets the `keep_going = input(...)` line.

## Task 7 stretch answers
- **Square:** `answer = first_number ** 2` (as an extra operation option, e.g. `s`).
- **Power:** `elif operation == "^": answer = first_number ** second_number`
- **Remainder:** `elif operation == "%": answer = first_number % second_number` (17 % 5 = 2).
- **Decimals:** change `int(...)` to `float(...)`.
- **Divide-by-zero shield:**
```python
elif operation == "/":
    if second_number == 0:
        answer = "You can't divide by zero!"
    else:
        answer = first_number / second_number
```
