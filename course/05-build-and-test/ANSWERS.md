# Lesson 05: Answers

1. By the **exit code**: 0 passes, anything else fails.
2. It runs the steps inside it with the working folder set to `course/app`
   (like `cd course/app`, then back).
3. No step calls it. Jenkins only runs what the Jenkinsfile asks for.
4. A `when` condition that is never true; an earlier stage failed; the stage is
   in the file but a typo or branch name prevents the condition from matching;
   the script is not referenced at all.
5. Green only means that the steps that *did* run returned 0. If a check is not
   in the pipeline, or ran 0 tests, nothing warned you.

## Break it

**A.** `test_add` fails:
```text
FAIL: test_add (test_calc.TestCalc.test_add)
AssertionError: -1 != 5
Ran 5 tests ... FAILED (failures=1)
Stage "Run" skipped due to earlier failure(s)
Stage "Package" skipped due to earlier failure(s)
ERROR: script returned exit code 1
```
Result `FAILURE`; Run and Package are skipped.

**B.** The build is **green** (`SUCCESS`). `check.py` fails when you run it by hand
(`python3 course/app/check.py; echo $?` prints `1`), but no stage runs it. Add:

```groovy
stage('Check') {
    steps {
        dir('course/app') { script { py 'check.py' } }
    }
}
```
Now the build goes red with `checking the config...` and `exit code 1`, which is
the honest result. Fix or delete `check.py` to get green again.
