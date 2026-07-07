# My Work Placement Day 🐍

Hi, I'm Tyler and I'm learning Python! 

This is everything I built on my work placement day. I started the morning knowing *zero* code, and by the end I'd written **two real programs**, a calculator and a maths quiz game and I typed every single line myself. I didn't copy any of it!

The best bits were the bugs. I found the sneaky **bug**, where the computer glued two numbers together instead of adding them (turns out it thought they were words, not numbers ). I also crashed my calculator on purpose by **dividing by zero**, then built a shield so it says *"I wouldnt do that if I was you"* instead of exploding. The hardest thing to understand was **indents** — how Python uses spaces to know what goes inside a loop — but once it clicked, my loops worked. 

In general I enjoyed making it but my favourite thing I made is the calculator's goodbye message: **"Goodbye Thank you for using the World 360!"** 

Dad set the whole day up and my AI teacher guided me with hints (but never gave me the answers. There was even a secret solutions file I wasn't allowed to peek at).

Things I learned: `print`, variables, `input`, turning text into numbers, `if` / `elif` / `else`, `while` loops, `for` loops, random numbers, and keeping score.

---

## About this project

This repository is a record of a one-day Python work placement for a nearly-13-year-old beginner. The goal wasn't to produce perfect code — it was to *learn by building*, discovering bugs, and fixing them. The programs are kept exactly as they were written, typos, personality and all.

### How the day was set up

Dad designed the day as two projects, each with a **workbook** (a task sheet the student follows) and an **AI teacher** to guide the work. The teaching rules were simple:

- The student types every line himself — the teacher only gives hints and asks questions.
- No answers are handed over; when stuck, the student is nudged toward the fix.
- A couple of classic bugs are hidden in the tasks *on purpose* (the `99` string-vs-number trap and dividing by zero) so the student can discover and fix them.
- Go at the student's pace and celebrate every working run.

The workbooks deliberately leave out the finished code so the student has to work it out. A separate teacher solutions file held the worked answers, used only by the teacher to spot mistakes — never shown to the student.

### Project structure

```
.
├── README.md                        ← you are here
├── calculator/                      ← Project 1 (morning)
│   ├── Callculator.py               ← Tyler's finished calculator
│   └── Python_Work_Placement_Day.md ← the calculator workbook / task sheet
├── maths-quiz/                      ← Project 2 (afternoon)
│   ├── Maths Quiz.py                ← Tyler's finished quiz game
│   └── Maths_Quiz_Challenge.md      ← the quiz workbook / task sheet
└── teacher/                         ← teacher-only material
    ├── Teacher_Playbook.md          ← rules for how the AI teacher runs the day
    └── Teacher_Solutions.md         ← worked answers (kept aside from the student)
```

### The two programs

**`calculator/Callculator.py`** — a four-function calculator. It asks for two numbers and an operation (`+`, `-`, `*`, `/`), prints the result, and loops until you type `no`. It handles decimals (uses `float`) and has a divide-by-zero shield so it warns you instead of crashing. Concepts used: variables, `input`, `float`, `if`/`elif`/`else`, a `while` loop, and a nested `if` for the shield.

**`maths-quiz/Maths Quiz.py`** — a maths quiz game. It asks 10 randomly generated addition questions, checks each answer, tells you if you're right (or what the answer should have been), keeps score, and prints your final total out of 10. Concepts used: the `random` module, a `for` loop with `range`, comparing values with `==`, and a score counter (`score = score + 1`).

### How to run

Both files are plain Python 3. The student used **Thonny** (a beginner-friendly editor), but you can run either from a terminal:

```bash
python3 calculator/Callculator.py
python3 "maths-quiz/Maths Quiz.py"
```

Then just answer the prompts.

### Want to try this yourself?

You can run the same kind of day for any beginner with an AI assistant acting as the teacher. The recipe is:

1. **Write a student workbook.** Break the project into small tasks that each teach *one* new thing, with a challenge and a "done when". Leave the finished code out — the point is they write it. (See the two `.md` workbooks here as templates.)
2. **Give the AI a teacher's brief.** Tell it the role, the rules, and where it's heading. The `teacher/Teacher_Playbook.md` file is exactly this.
3. **Optionally give the AI a solutions file** so it can spot mistakes without handing over answers.
4. **Let the learner drive.** They type; the AI guides. Have them share screenshots so the AI can see errors and point at the wrong line.

The most important part is *how you prompt the AI*. A few things that made this work well:

- **Set the role and the golden rule up front:** "You are a patient coding teacher for a beginner. They type every line themselves. Guide with hints and questions — never paste the finished code."
- **Tell it to let them struggle a little:** "When they're stuck, ask a guiding question first. Only reveal more if they're getting frustrated."
- **Ask it to leave bugs in on purpose:** discovering and fixing a real bug teaches more than perfect code ever will.
- **Ask it to check understanding:** "Before they run the code, ask them to predict what will happen."
- **Tell it the audience:** age and experience level, so it pitches explanations right and stays encouraging.

Example starter prompt:

> "Be a friendly Python teacher for my 12-year-old beginner. Work through the tasks in this workbook one at a time. They do all the typing — you only give hints and ask questions, never the full answer. Let them hit and fix their own bugs, check they understand before moving on, and celebrate every working run."

### Note on the code

This is genuine beginner work, preserved on purpose. There are small quirks — a filename typo (`Callculator.py`), a repeated check in the quiz's scoring — that were left in because they're part of the learning story. Every line was written by the student.
