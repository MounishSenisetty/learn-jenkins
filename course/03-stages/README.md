# Lesson 03: Stages, environment, post actions

**Time:** 1 hour. **Needs:** [Lesson 02](../02-first-pipeline/README.md).

## Goal

Split a pipeline into stages, share values with environment variables, run
cleanup with `post`, skip stages with `when`, and add time limits.

## The idea

Stages make the build easy to read: if "Test" is red, you know the problem is in
testing, not in building. Jenkins draws one box per stage.

Useful blocks:

- **`environment { NAME = 'value' }`**: variables every step can read. Jenkins also
  provides some, like `BUILD_NUMBER` and `JOB_NAME`.
- **`options { ... }`**: settings for the whole run. `timestamps()` puts a time on
  every log line. `timeout(...)` stops a build that hangs.
- **`when { ... }`**: run a stage only if a condition is true. Otherwise the stage
  is **skipped** (not failed).
- **`post { always / success / failure { ... } }`**: steps that run at the end,
  depending on the result. Use them for cleanup and notifications.

A stage failing makes the rest of the stages skip, then `post` still runs.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile)

## Steps

1. **New Item** -> name `stages-demo` -> **Pipeline** -> **OK**.
2. Paste [`Jenkinsfile`](Jenkinsfile) into **Script**. **Save**. **Build Now**.
3. Open build **#1** -> **Console Output**.

## Expected output

```text
[2026-12-14T07:27:16.380Z] Timeout set to expire in 5 min 0 sec
[2026-12-14T07:27:16.445Z] Building calc, build number 1
[2026-12-14T07:27:16.530Z] Testing...
Stage "Deploy" skipped due to when conditional
[2026-12-14T07:27:16.802Z] This runs at the end, pass or fail.
[2026-12-14T07:27:16.822Z] The build passed.
Finished: SUCCESS
```

(Times differ.) The job page shows three stage boxes; **Deploy** is greyed out
(skipped).

## Break it

1. Remove the `//` in front of `error 'Pretend a test failed'`. Build. What
   happens to the **Deploy** stage and to the `post` messages?
2. Add `DEPLOY = 'yes'` under `environment` (next to `APP_NAME`). Remove the
   `error` line again. Build. What changes?

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Expected a step` / `Undefined section` | A block is in the wrong place (for example `when` outside a `stage`). Compare with the file. |
| `${APP_NAME}` prints literally | You used single quotes. Use double quotes `"..."` for text with `${...}`. |
| Stage Test did not run `echo` | Check you removed only the `//`, not the whole line. |

## Quiz

1. What is the difference between a *failed* stage and a *skipped* stage?
2. When does `post { always { ... } }` run?
3. Why use `timeout`?
4. How do you read the build number inside a pipeline?
5. Which quotes let you write `"Hello ${NAME}"`?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 04, Jenkinsfile from Git](../04-jenkinsfile-from-git/README.md).
