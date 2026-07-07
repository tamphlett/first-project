# 🐍 Work Placement Day: Build Your Own Calculator in Python

Welcome to your first day as a software engineer! Today you're going to build a real, working calculator — and here's the important bit: **you** are going to write it, line by line. Not copy it. Write it. That's how it actually goes into your brain.

You don't need any experience. Each task teaches you one new tool, then challenges you to use it. If you get stuck, that's totally normal — getting stuck and then unstuck is basically the whole job. Ask your teacher (that's me!) whenever you like.

**Your rule for today:** type it yourself, run it, break it, fix it.

---

## The plan for the day

We'll work in short chunks with breaks. Roughly:

| Time | What we're doing |
|------|------------------|
| 9:00 – 9:30 | Setup + say hello to Python |
| 9:30 – 10:30 | Task 1: Your first program |
| 10:30 – 10:45 | ☕ Break |
| 10:45 – 12:00 | Task 2 & 3: Variables and getting input |
| 12:00 – 12:45 | Task 4: Your first calculation |
| 12:45 – 1:30 | 🍕 Lunch |
| 1:30 – 2:45 | Task 5: A calculator that does all four operations |
| 2:45 – 3:00 | ☕ Break |
| 3:00 – 4:15 | Task 6: Make it run again and again (loops) |
| 4:15 – 4:30 | ☕ Break |
| 4:30 – 5:30 | Task 7: Bonus powers (stretch goals) |
| 5:30 – 6:00 | Show it off + wrap up |

Don't worry about keeping exactly to time. If something's fun, we stay on it.

---

## Setup: getting Python ready

You'll be writing your code in **Thonny** — a Python editor made for people who are just starting. It's already installed and ready to go, so all you need to do is open it.

When Thonny opens you'll see two areas: a big **editor** at the top (where you write your code) and a **shell** at the bottom (where the answers appear). You write code up top, press the green **Run** button, and watch the bottom.

That's it — you're ready.

---

## Task 1: Say hello 👋

**New tool: `print()`** — this tells the program to show something on screen. Words go inside the brackets, wrapped in quote marks.

Here's the tiny example (type it out, don't paste):

```python
print("Hello, world!")
```

👀 **What you should see** in the shell at the bottom:

```
Hello, world!
```

🎯 **Your challenge:** make the program print *your* name and one thing about you — like "Hi, I'm Alex and I'm learning Python!" You write it.

✅ **Done when:** you can make the computer print any message you want.

---

## Task 2: Boxes that hold numbers (variables)

**New tool: variables** — a labelled box you put a value in to use later. The `=` sign means "put this value into this box" (not "equals" like in maths).

Tiny example to show how a box works:

```python
score = 10
print(score)
```

🎯 **Your challenge:** you write a program that makes **two** boxes with numbers in them, then prints them added together. (You'll need the `+` symbol.)

👀 **What you should see** if your boxes hold 10 and 5:

```
15
```

✅ **Done when:** you've stored two numbers of your own and added them together — all your own typing.

> 💡 Predict the answer *before* you run it. Were you right?

---

## Task 3: Ask the human a question (input)

**New tool: `input()`** — this pauses the program and asks the person to type something.

Tiny example:

```python
name = input("What is your name? ")
print(name)
```

🎯 **Your challenge:** write a program that asks for **two numbers** and prints them added together — but this time the numbers come from `input()`, not from boxes you filled in yourself.

Run it and type `10` then `5`. Look *very* carefully at the answer. Is it what you expected? If something strange happens, don't fix it yet — call me over and tell me what you see. 🤔

✅ **Done when:** you've spotted the weird result, worked out *why* it happens (with a hint or two from me), and fixed it.

> 💡 There's a genuine trap hiding in this task that catches out professional engineers too. Finding it is the whole point — no peeking for the answer.

---

## Task 4: Your first proper calculation 🧮

By now you've got all the pieces. Time to put them together yourself.

🎯 **Your challenge:** write a program that:
1. asks for two numbers,
2. works out the answer,
3. prints a nice sentence with the answer in it.

Then, because you like maths — change it so it **multiplies** instead of adds. (The multiply symbol in Python is `*`.)

👀 **What you should see** (typing 12 then 8, adding):

```
The answer is 20
```

✅ **Done when:** you can make it add OR multiply just by changing one symbol.

> 💡 The maths symbols in Python: `+` add, `-` subtract, `*` multiply, `/` divide.

---

## Task 5: A calculator that does everything ➕➖✖️➗

Now for the real thing: a calculator that asks which operation you want, then does the right one. This needs a new tool.

**New tool: `if` / `elif` / `else`** — this lets the program make a decision. Here's a tiny example (about the weather, *not* the calculator — you'll build the calculator part yourself):

```python
weather = input("Sunny or rainy? ")

if weather == "sunny":
    print("Wear sunglasses!")
elif weather == "rainy":
    print("Take an umbrella!")
else:
    print("I'm not sure what to wear.")
```

Notice: `if` asks a question, `elif` means "else, if..." (the next question), `else` catches everything else. `==` (two equals signs) means "is this equal to?". The indented lines are spaced in — Thonny adds that for you after the `:`.

🎯 **Your challenge:** using that pattern, build a calculator that asks for two numbers and an operation (`+`, `-`, `*` or `/`), then prints the right answer. Add an `else` for when someone types something silly.

Then try to **break it on purpose**: what happens if you divide by 0? What if you type `x` for the operation? Tell me what you find.

✅ **Done when:** all four operations work, and you've tried to break it.

---

## Task 6: Do it again and again (loops) 🔁

Right now your calculator does one sum then stops. A real one keeps going. New tool time.

**New tool: `while` loop** — repeats code while something stays true. Tiny example:

```python
answer = "yes"

while answer == "yes":
    print("Still going!")
    answer = input("Again? yes or no: ")

print("All done!")
```

🎯 **Your challenge:** wrap your calculator from Task 5 inside a `while` loop so it asks "Do another? yes or no" at the end and keeps going until the person types `no`. Finish with a goodbye message of your choice.

✅ **Done when:** you can do 5 calculations in a row, then quit by typing `no`.

---

## Task 7: Bonus powers (stretch goals) 🚀

You've built a real calculator! If there's time, pick any of these to add — in any order, whatever sounds fun. Work them out yourself; I'll help if you get stuck.

1. **Squares.** Add an option that squares the first number. Try `first_number ** 2` — `**` means "to the power of".
2. **Powers.** Add an option that does "first number to the power of second number" using `**`.
3. **Remainder.** Add a `%` option. `%` gives the remainder after dividing — try to predict `17 % 5` before you run it.
4. **Decimals.** Make it handle numbers like `3.5` (hint: `float` instead of `int`).
5. **Divide-by-zero shield.** Add a check so dividing by 0 prints a friendly warning instead of crashing.
6. **Make it yours.** Add emojis, jokes, or a cool name for your calculator.

✅ **Done when:** you've added at least one bonus feature you're proud of.

---

## End of day: show it off 🏆

Before we finish:

1. Run your finished calculator one last time and show it off.
2. What was the trickiest bug you fixed today?
3. What would you add if you had another day?

**Look what you did today.** You started with zero experience and *wrote* a working program from scratch — variables, input, `if` statements, loops — the same building blocks professional engineers use every single day. And you didn't copy it, you built it. That's genuinely brilliant for day one.

Well done. 🐍💚
