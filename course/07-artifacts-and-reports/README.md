# Lesson 07: Artifacts and test reports

**Time:** 1 hour. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Keep the files a build produces (**artifacts**), and show test results as a table
and trend instead of raw log text.

## The idea

- A build's **workspace** can be cleaned or reused. To keep a file for later, use
  **`archiveArtifacts`**: Jenkins copies it to the controller and attaches it to that
  build. `fingerprint: true` records a checksum so you can tell which builds used
  the same file.
- Test frameworks can write a **JUnit XML** file (a standard report format).
  The **`junit`** step reads it and Jenkins shows pass/fail counts and the failing
  test names. Put `junit` in a `post { always { ... } }` so the report appears
  **even when tests fail**; that is when you need it most.

The example app has [`../app/run_tests.py`](../app/run_tests.py), which runs the
tests and writes `test-results/results.xml`.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile)

## Steps

1. New job `reports-demo`: **Pipeline script from SCM**, branch `*/lab`,
   **Script Path** `course/07-artifacts-and-reports/Jenkinsfile`.
2. **Build Now**.
3. Open the build. Click **Test Result** and **Build Artifacts** (or **Artifacts**).

## Expected output

Log (trimmed):

```text
+ python3 run_tests.py
test_add (test_calc.TestCalc.test_add) ... ok
...
Ran 5 tests in 0.000s

OK
Post stage
Recording test results
+ python3 package.py
built dist/calc-1.0.0.zip
Archiving artifacts
Recording fingerprints
Finished: SUCCESS
```

**Test Result** shows `5 tests, 0 failures`. **Artifacts** lists
`course/app/dist/calc-1.0.0.zip`: click it to download.

## Break it

1. **A failing test.** In `calc.py` change `return a + b` to `return a - b`,
   commit, build. Open **Test Result**. What do you see that the plain log does not
   give you as easily? Undo the change.
2. **A test that never runs.** Rename `course/app/test_calc.py` to
   `course/app/calc_tests.py` (`git mv`), commit, build. What does the build do?
   Why is that good? Rename it back.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `No test report files were found` | The path in `junit` does not match where the XML was written. Paths are relative to the **workspace**, so include `course/app/`. |
| Report missing when tests fail | `junit` is in `steps` after the failing step, so it is never reached. Put it in `post { always { ... } }`. |
| `Archiving artifacts` finds nothing / `No artifacts found that match the file pattern` | The `dist` folder was not created, or the pattern is wrong. Print the folder with `ls`/`dir` before archiving. |
| `ERROR: no tests were found` | The runner found 0 tests (names must be `test_*.py`). `run_tests.py` fails on purpose so an empty run is never green. |
| Old artifacts fill the disk | Add `options { buildDiscarder(logRotator(numToKeepStr: '10', artifactNumToKeepStr: '5')) }`. |
| `[Checks API] No suitable checks publisher found.` | Harmless message; no GitHub/Bitbucket "checks" plugin is configured. |

## Quiz

1. What is an artifact, and which step keeps one?
2. Why put `junit` in `post { always { ... } }`?
3. What does `fingerprint: true` do?
4. Why does `run_tests.py` fail when it finds 0 tests?
5. How can you stop artifacts from using all your disk space?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 08, Credentials](../08-credentials/README.md).
