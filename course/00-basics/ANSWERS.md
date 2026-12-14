# Lesson 00: Answers

1. **Continuous Integration.** Code changes are built and tested automatically,
   every time. It finds broken code early, when it is cheap to fix.
2. The **controller** is the Jenkins server (web page, settings, scheduling).
   An **agent** is a computer or container that does the actual work for it.
3. The folder on a node where one job keeps its files while a build runs.
4. **Red.** Any exit code other than 0 means failure.
5. `SUCCESS`, `FAILURE`, `UNSTABLE`, `ABORTED`.

## Break it

Running the tests fails with `FAIL: test_add` and `AssertionError: -1 != 5`
(2 - 3 is -1). The exit code is `1`. `git checkout calc.py` restores the file.
