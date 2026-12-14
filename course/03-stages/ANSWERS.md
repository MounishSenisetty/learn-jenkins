# Lesson 03: Answers

1. A **failed** stage ran and an error stopped it (red). A **skipped** stage never
   ran, because a `when` was false or an earlier stage failed.
2. At the end of every run, whatever the result.
3. So a hung build ends by itself (result `ABORTED`) and does not block an
   executor forever.
4. `${BUILD_NUMBER}` or `${env.BUILD_NUMBER}` in a double-quoted string.
5. Double quotes.

## Break it

1. The **Test** stage fails with `ERROR: Pretend a test failed`. The log says
   `Stage "Deploy" skipped due to earlier failure(s)`. `post` still runs:
   you see `This runs at the end, pass or fail.` and `The build failed.` (not
   `The build passed.`). Result: `FAILURE`.
2. With `DEPLOY = 'yes'` the `when` is true, so Deploy runs and prints
   `Deploying...`.
