# Lesson 05: Build and test the app

**Time:** 1 hour. **Needs:** [Lesson 04](../04-jenkinsfile-from-git/README.md).

## Goal

Run the example app's tests in Jenkins, make a build fail on a failing test, and
learn to spot a script that is **never run**.

## The idea

A CI build has three jobs: **build** (prepare the code), **test** (check it
works), **package** (make something you can ship). Jenkins does not know how to
build your app. It only runs the commands you give it and looks at their **exit
code** (0 = green).

Two helpers used in this lesson:

- `dir('course/app') { ... }`: run the steps inside that folder (like `cd`).
- `def py(String args) { ... }`: a small function that runs Python on any system
  (`python3` on Linux/macOS, `python` on Windows). The pipeline calls it from a
  `script { }` block, where ordinary program code is allowed.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): stages Test, Run and Package.
- The app: [`../app/`](../app/): `calc.py`, `test_calc.py`, `package.py`.

## Steps

1. Create a job `build-and-test` (**Pipeline script from SCM**, as in lesson 04).
   URL as before, branch `*/lab`, **Script Path**
   `course/05-build-and-test/Jenkinsfile`.
2. **Build Now**. Open **Console Output**.

## Expected output

```text
Running in /var/jenkins_home/workspace/build-and-test/course/app
+ python3 -m unittest -v
test_add (test_calc.TestCalc.test_add) ... ok
test_divide (test_calc.TestCalc.test_divide) ... ok
test_divide_by_zero (test_calc.TestCalc.test_divide_by_zero) ... ok
test_multiply (test_calc.TestCalc.test_multiply) ... ok
test_subtract (test_calc.TestCalc.test_subtract) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
+ python3 calc.py add 2 3
5.0
+ python3 package.py
built dist/calc-1.0.0.zip
Finished: SUCCESS
```

## Break it

**A. Make a test fail.** In `course/app/calc.py` change `return a + b` to
`return a - b`. Commit (`git commit -am "break add"`) and build. Read the log:
which test failed? Which stages did not run?

Undo it (`git revert HEAD` or `git checkout HEAD~1 -- course/app/calc.py` then commit).

**B. A script that is never run.** Create `course/app/check.py`:

```python
import sys
print("checking the config...")
sys.exit(1)        # this check always fails
```

Commit it and build. Is the build green or red? Why? Then add a stage to the
Jenkinsfile that runs it, commit, and build again.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `python3: not found` (exit 127) | Python is not installed on that node, or not on its `PATH`. Install it, or restart Jenkins after changing `PATH`. On Windows the command is `python`. |
| `ModuleNotFoundError: No module named 'calc'` | The step ran in the wrong folder. Wrap it in `dir('course/app') { ... }`. |
| `Ran 0 tests` / `NO TESTS RAN` | Test files must be named `test*.py` and tests must start with `test`. |
| **Build is green but a check never happened** | The script exists in the repo but **no step runs it**. A file in Git does nothing until a `sh`/`bat` step calls it. List what your pipeline *actually* runs by reading the `+ command` lines in the log. Also check `when` conditions that are always false (the log says `Stage "X" skipped due to when conditional`) and stages hidden behind a typo in a branch name. |
| `Permission denied` running `./script.sh` | The file is not executable. `chmod +x script.sh`, `git update-index --chmod=+x script.sh`, commit. (Or call it with `sh script.sh`.) |

## Quiz

1. How does Jenkins decide a `sh` step passed or failed?
2. What does `dir('course/app') { ... }` do?
3. A new `check.py` is in the repo, but the build ignores its failure. Why?
4. Name two ways a stage can silently never run.
5. Why is it risky to treat "green" as "everything was checked"?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 06, Triggers](../06-triggers/README.md).
