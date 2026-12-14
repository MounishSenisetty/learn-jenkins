# Lesson 00: Basics

**Time:** 1.5 hours. **Needs:** nothing.

## Goal

Learn the words and the three tools (Git, a terminal, Python) you need before
Jenkins makes sense. No Jenkins yet.

## 1. CI and CD

- **Continuous Integration (CI)**: every time someone changes the code, a
  computer automatically builds it and runs the tests. You find broken code in
  minutes, not weeks.
- **Continuous Delivery / Deployment (CD)**: after the tests pass, the computer
  also prepares (delivery) or publishes (deployment) the new version.
- **Jenkins** is a program that does this work for you. You tell it *what* to do
  in a text file; it does it every time, the same way.

A **build** is one run of that work. It ends in a **result**:
`SUCCESS` (green), `FAILURE` (red), `UNSTABLE` (yellow: it ran but tests failed),
or `ABORTED` (stopped by a person or a time limit).

## 2. The Jenkins parts

| Word | Meaning |
|---|---|
| **Controller** | The Jenkins server. It has the web page, stores settings and history, and decides what runs where. (Older docs say "master".) |
| **Agent** | A computer (or container) that does the actual work for the controller. A controller can have many agents. |
| **Node** | Any computer Jenkins can run work on: the controller itself (the **built-in node**) or an agent. |
| **Executor** | One "slot" on a node that runs one build at a time. A node with 2 executors runs 2 builds at once. |
| **Job** (or **project**) | A saved recipe: what to run and when. |
| **Pipeline** | A job whose recipe is code. It is written in a file called a **Jenkinsfile**. |
| **Stage** | A named part of a pipeline, such as Build or Test. |
| **Step** | One action inside a stage, such as "run this command". |
| **Workspace** | The folder on a node where one job keeps its files while it runs. |
| **Artifact** | A file a build keeps after it finishes (a zip, a report). |
| **Plugin** | An add-on that gives Jenkins a new ability (Git, Docker, and so on). |
| **Credential** | A stored secret (password, token, key) that Jenkins hands to a build safely. |
| **Trigger** | What starts a build: a person, a schedule, or a code change. |

Picture it: the **controller** is a restaurant manager who takes orders (jobs)
and hands them to **agents** (cooks). Each cook works at a **workspace** (a
counter) and produces **artifacts** (dishes).

```
  you / Git change / schedule
            |
            v
     +-------------+        +----------+
     | Controller  |------->|  Agent 1 |  workspace/job-a
     | (web page,  |        +----------+
     |  settings)  |        +----------+
     +-------------+------->|  Agent 2 |  workspace/job-b
                            +----------+
```

## 3. Git in ten minutes

**Git** keeps the history of your files. A **repository** (repo) is a folder
Git watches. A **commit** is a saved snapshot with a message. A **branch** is a
separate line of work. A **clone** is a copy of a repo. A **remote** is a repo
on another computer or website. A **URL** like `https://example.com/team/app.git`
or a folder path tells Git where a remote is.

Install Git:

- **Linux (Debian/Ubuntu):** `sudo apt install git`  (Fedora: `sudo dnf install git`)
- **macOS:** `xcode-select --install` or `brew install git`
- **Windows:** download "Git for Windows" from <https://git-scm.com/download/win>

Tell Git who you are (use any name; this stays on your computer):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

The five commands you need:

```bash
git status                  # what changed?
git add file.txt            # stage a change
git commit -m "message"     # save a snapshot
git log --oneline           # show history
git switch -c my-branch     # create and move to a branch
```

## 4. Terminal commands

A **terminal** is a window where you type commands. On Linux/macOS it runs
**bash** (or zsh). On Windows use **PowerShell**.

| Task | Linux / macOS (bash) | Windows (PowerShell) |
|---|---|---|
| Where am I? | `pwd` | `pwd` |
| List files | `ls` | `ls` (or `dir`) |
| Change folder | `cd course` | `cd course` |
| Go up one folder | `cd ..` | `cd ..` |
| Make a folder | `mkdir lab` | `mkdir lab` |
| Show a file | `cat file.txt` | `Get-Content file.txt` |
| Copy a file | `cp a.txt b.txt` | `Copy-Item a.txt b.txt` |
| Delete a file | `rm a.txt` | `Remove-Item a.txt` |
| Set a variable for one session | `export NAME=value` | `$env:NAME = "value"` |
| Print a variable | `echo $NAME` | `echo $env:NAME` |

Two ideas used all course long:

- An **exit code** is a number a command returns when it ends. `0` means "worked".
  Anything else means "failed". Jenkins marks a step red when the exit code is not 0.
  Check the last one with `echo $?` (bash) or `echo $LASTEXITCODE` (PowerShell).
- An **environment variable** is a named value that programs can read, like `PATH`.

## 5. Python in five minutes

The example app is written in **Python** because it needs no extra libraries.
Check your install:

| | Linux / macOS | Windows |
|---|---|---|
| Command | `python3 --version` | `python --version` |

You need 3.9 or newer. If missing: Linux `sudo apt install python3`, macOS
`brew install python`, Windows <https://www.python.org/downloads/> (tick
"Add python.exe to PATH").

> Windows note: type `python` where this course shows `python3`.

## Steps: meet the example app

The app is in [`../app/`](../app/): a tiny calculator with tests.

```bash
git clone https://github.com/<owner>/learn-jenkins.git   # or use the copy you already have
cd learn-jenkins/course/app
python3 calc.py add 2 3
python3 -m unittest -v
```

On Windows PowerShell use `python` instead of `python3`.

## Expected output

```text
5.0
test_add (test_calc.TestCalc.test_add) ... ok
test_divide (test_calc.TestCalc.test_divide) ... ok
test_divide_by_zero (test_calc.TestCalc.test_divide_by_zero) ... ok
test_multiply (test_calc.TestCalc.test_multiply) ... ok
test_subtract (test_calc.TestCalc.test_subtract) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

This is exactly what Jenkins will run for you later.

## Break it

Open `course/app/calc.py` and change `return a + b` (in `add`) to `return a - b`.
Run the tests again. Which test fails, and what exit code do you get? Undo the
change with `git checkout calc.py`.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `python3: command not found` (Windows) | On Windows the command is `python`. |
| `python` opens the Microsoft Store | Install Python from python.org and tick "Add to PATH"; or turn off the "App execution aliases" for Python in Windows Settings. |
| `git: command not found` | Install Git (section 3), then open a **new** terminal. |
| `No module named calc` | You are not inside `course/app`. Run `pwd` and `cd` there. |

## Quiz

1. What does CI stand for, and what problem does it solve?
2. What is the difference between a controller and an agent?
3. What is a workspace?
4. A command ends with exit code 2. Will Jenkins mark the step green or red?
5. Name the four build results.

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 01, Set up Jenkins](../01-setup/README.md).
