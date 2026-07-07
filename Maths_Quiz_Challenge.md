# 🎯 Extension Project: Build Your Own Maths Quiz Game

You built a whole calculator this morning — variables, `input()`, `int()`, `if`/`elif`/`else`, loops, even a divide-by-zero shield. Seriously impressive. 🏆

Now you're going to build something that uses *all* of it, plus a couple of brand-new tricks: a **maths quiz game** that fires questions at you, checks if you got them right, and keeps score.

**Same rule as this morning:** you type it yourself, run it, break it, fix it. This time you're going to work out *most* of it on your own — I'm here for hints and nudges, but the goal is for *you* to be the one who cracks each bit. You've got the skills now. 💪

Here's what your finished game should feel like when you run it:

```
Question 1: What is 7 + 3?
Your answer: 10
Correct! ✅

Question 2: What is 6 + 8?
Your answer: 12
Incorrect. The answer was 14. ❌

...
You got 4 out of 5! 🎉
```

---

## The plan

We'll build it up one small piece at a time, testing after each step:

| Step | What you'll build |
|------|-------------------|
| Task 1 | Make the computer pick a **random** number |
| Task 2 | Ask a maths question about two random numbers |
| Task 3 | Check if the player got it **right or wrong** |
| Task 4 | Ask **five** questions in a row (a loop) |
| Task 5 | Keep **score** and show it at the end |
| Task 7 | Bonus powers 🚀 (make it yours) |

Take it at your pace. Test after every step — a game that works at each stage beats a big one that doesn't run.

---

## Task 1: Roll the dice 🎲

Right now, *you* decide every number in your program. But a quiz is boring if the questions are always the same! We need the computer to pick numbers **randomly** — like rolling a dice.

**New tool: the `random` toolbox.** Python has extra toolboxes you can switch on when you need them. To use the random one, you put this line at the very **top** of your program:

```python
import random
```

That gives you a new power: `random.randint(1, 10)` — this hands you a **random whole number** somewhere between 1 and 10.

🎯 **Your challenge:** at the top of a new file, `import random`, then make a variable that holds a random number between 1 and 10, and `print` it. Run your program **five times** — do you get different numbers?

✅ **Done when:** you can print a surprise number that changes each time you run it.

> 💡 Before you run it, predict: will `random.randint(1, 10)` ever give you a `10`? Will it ever give you a `1`?

---

## Task 2: Ask the question ❓

Now let's turn two random numbers into an actual maths question.

🎯 **Your challenge:** 
1. Make **two** random numbers (you know how from Task 1). Give them clear names, like `number1` and `number2`.
2. Ask the player the question using `input()` — something like `"What is 7 + 3? "`, but with your *actual* random numbers in it, not 7 and 3.
3. Store what they type, and `print` it back so you can see it worked.

🤔 **The tricky bit:** how do you put your random numbers *into* the question text? You met this trick this morning — remember printing `"The answer is", answer` with a comma? The same comma trick works inside `input()` too... or see if you can find another way.

✅ **Done when:** the program shows a question using two random numbers and lets the player type an answer.

> 💡 There's a sneaky trap waiting in the next task that you *already beat once today*. When you get the player's answer, have a think: is it coming in as a **number**, or as **text**? 👀

---

## Task 3: Right or wrong? ✅❌

This is the heart of the game: check the player's answer against the *real* answer.

🎯 **Your challenge:**
1. Work out the **real** answer yourself in code (what's `number1 + number2`?). Store it in a variable.
2. Use `if` / `else` to compare the player's answer to the real answer.
3. If they match, print `"Correct!"`. If they don't, print `"Incorrect. The answer was ..."` with the real answer shown.

🤔 **Watch out:** to compare two things for "are they the same?", which symbol do you need — `=` or `==`? (Remember this morning!) And if your check *always* says "Incorrect" even when you type the right number... think back to the `99` bug. Is the player's answer a number or a word? What tool turns a word into a number?

✅ **Done when:** typing the correct answer says "Correct!" and a wrong answer tells you what it should have been.

---

## Task 4: Five questions in a row 🔁

One question isn't much of a quiz. Let's ask five.

**New tool: the `for` loop.** This morning you used a `while` loop (repeat *while* something is true). A `for` loop is perfect when you want to repeat an *exact number of times*. Here's the shape:

```python
for i in range(5):
    print("This line runs 5 times!")
```

`range(5)` means "do this 5 times." Everything **indented** underneath repeats — just like your calculator loop. 📦

🎯 **Your challenge:** wrap your question-and-check code (Tasks 2 and 3) inside a `for` loop so the game asks **five** questions in a row.

🤔 **Think about:** which lines need to go *inside* the loop (indented), and which stay *outside*? Everything that should happen *every question* goes inside.

✅ **Done when:** you can answer five different questions in one run.

> 💡 Bonus nicety: can you make it say `Question 1:`, `Question 2:`, and so on? The `i` in `for i in range(5)` counts for you — though it starts at 0, not 1. Can you work out how to fix that? 🤔

---

## Task 5: Keep score 🏆

A quiz needs a score! For this we use a **counter** — a variable that goes *up by one* each time you're right.

**New idea: a counter.** Before the loop starts, make a box holding zero:

```python
score = 0
```

Then, each time the player gets one right, you add 1 to it:

```python
score = score + 1
```

That line looks weird — it means "take the score, add one, and put it back in the box." It's how you count things up.

🎯 **Your challenge:**
1. Make `score = 0` **before** your loop (so it starts fresh).
2. Inside your "Correct!" part, add one to the score.
3. **After** the loop finishes, print a final message like `"You got 4 out of 5!"`.

🤔 **Think about:** where does `score = 0` go — inside the loop or outside? (Hint: if it's inside, it resets every question — remember the infinite-loop trap this morning? Same idea!)

✅ **Done when:** the game counts your correct answers and shows your final score at the end.

---

## Task 7: Bonus powers 🚀

You've built a real quiz game! If you've got time and energy, pick any of these — in any order, whatever sounds fun:

1. **Mix up the maths.** Right now every question is `+`. Can you make it *randomly* pick between `+`, `-`, and `*`? (Hint: `random.choice(["+", "-", "*"])` picks a random one from a list. Then you'll need `if`/`elif` to work out the real answer for each.)
2. **Choose how many questions.** Ask the player how many questions they want at the start, and use that number in your `range(...)`.
3. **Percentage score.** Turn "4 out of 5" into a percentage. (Hint: `score / total * 100`.)
4. **Harder mode.** Use bigger random numbers, like `random.randint(1, 100)`.
5. **Streaks.** Count how many you get right *in a row* and cheer extra loud for a streak.
6. **Play again.** Wrap the *whole* game in a `while` loop so it offers "Play again? yes or no" at the end — just like your calculator this morning.
7. **Make it yours.** Add a cool name, emojis, jokes, or a silly message for a wrong answer.

✅ **Done when:** you've added at least one bonus feature you're proud of.

---

## Show it off 🏅

When you're done:

1. Run your quiz and play a full round.
2. What was the trickiest bug you had to fix this time?
3. Which bit did you figure out completely on your own?

Look at what you've done today: you went from *zero* to building **two** real programs — a calculator *and* a quiz game — using the exact same tools professional engineers use every day. And you worked more and more of it out yourself as the day went on. That's exactly how coding works. Brilliant effort. 🐍💚
