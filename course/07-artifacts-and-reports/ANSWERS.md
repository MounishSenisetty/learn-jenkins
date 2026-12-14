# Lesson 07: Answers

1. A file a build keeps after it ends (zip, report). `archiveArtifacts` keeps it.
2. So the report is recorded whether the stage passed or failed.
3. It stores a checksum of the file so Jenkins can show where that exact file
   was produced and used.
4. A run with 0 tests proves nothing; it usually means test files are misnamed.
   Failing makes the problem visible.
5. Use `buildDiscarder(logRotator(...))` to limit how many builds and artifacts are kept.

## Break it

1. The build is `FAILURE`; **Test Result** shows `1 failed`, `4 passed`, and lists
   `test_add` as failed with the assertion text `AssertionError: -1 != 5`.
   (Real run: pass 4, fail 1.) The report appears because `junit` runs in `post`.
2. The build **fails** with:
   ```text
   Ran 0 tests in 0.000s
   NO TESTS RAN
   ERROR: no tests were found. Are test files named test_*.py?
   ```
   Failing is good: a silent green build with no tests would hide the problem.
