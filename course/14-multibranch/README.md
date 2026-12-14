# Lesson 14: Multibranch pipelines

**Time:** 1 hour 15 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Make Jenkins create a job for every branch automatically, so each branch is built
and tested by itself.

## The idea

Teams work in **branches** (lesson 00). Making a job by hand for each branch does
not scale. A **Multibranch Pipeline** is a folder-like job that:

1. **scans** the repository for branches (and pull requests, on hosting sites),
2. creates a child job for each branch that contains a `Jenkinsfile`,
3. removes the child jobs when branches disappear.

The `Jenkinsfile` is read **from each branch**, so a branch can even change its own
pipeline. The variable `env.BRANCH_NAME` tells the build which branch it is on, and
`when { branch '...' }` runs a stage on selected branches only.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): tests on every branch; the `Release` stage is skipped on `feature-*` branches.

## Steps

1. Create two extra branches and give one a bug (`feature-y` breaks `multiply`):

   ```bash
   git switch lab
   git branch feature-x
   git switch -c feature-y
   ```
   Edit `course/app/calc.py`: in `multiply` change `a * b` to `a + b`.
   ```bash
   git commit -am "feature-y: change multiply"
   git switch lab
   ```
2. **New Item** -> `multibranch-demo` -> **Multibranch Pipeline** -> **OK**.
3. **Branch Sources -> Add source -> Git**. **Project Repository:**
   `file:///repos/learn-jenkins` (or your path).
4. **Build Configuration:** *by Jenkinsfile*, **Script Path**
   `course/14-multibranch/Jenkinsfile`.
5. **Save**. Jenkins scans at once. If not, click **Scan Multibranch Pipeline Now**.
6. Open the folder: you see jobs `lab`, `feature-x`, `feature-y`. Open each.

> The Jenkinsfile must exist **on each branch**. Create the branches *after*
> committing the course files to `lab`.

## Expected output

Scan log (**Scan Multibranch Pipeline Log**):

```text
Checking branch feature-x
    ‘course/14-multibranch/Jenkinsfile’ found
  Met criteria
Scheduled build for branch: feature-x
...
Processed 3 branches
Finished: SUCCESS
```

Builds (real run with branches `main`, `feature-x`, `feature-y`):

| Branch | Result | Why |
|---|---|---|
| `lab` (or `main`) | SUCCESS | tests pass, `Release` runs `package.py` |
| `feature-x` | SUCCESS | tests pass, `Stage "Release" skipped due to when conditional` |
| `feature-y` | FAILURE | the broken `multiply` fails `test_multiply` |

## Break it

1. Change **Script Path** to `course/14-multibranch/Jenkinsfil` (a typo) and scan. What
   does the scan log say? How many branch jobs are created?
2. Fix it. Create a new branch `feature-z` and rescan. How long until its job exists
   if you do nothing? (Hint: look at **Scan Multibranch Pipeline Triggers**
   in the folder's configuration.)

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| No branch jobs appear; scan log says `not found` / `Does not meet criteria` | The Script Path is wrong, or the branch has no Jenkinsfile at that path. Fix the path; check `git ls-tree -r <branch> --name-only`. |
| A new branch does not appear | Jenkins has not rescanned. Click **Scan Multibranch Pipeline Now**, or enable **Periodically if not otherwise run** (needs a webhook or an interval). |
| Scan fails with `ALLOW_LOCAL_CHECKOUT` / URL errors | Same causes as [lesson 04](../04-jenkinsfile-from-git/README.md). |
| A deleted branch job lingers | Orphaned-item strategy keeps or deletes old jobs; set it in the folder configuration. |
| All branches build at once and overload Jenkins | Limit executors, or add a branch filter (Behaviours -> *Filter by name*). |

## Quiz

1. What does a Multibranch Pipeline create for each branch?
2. Where is the Jenkinsfile read from?
3. Which variable holds the branch name?
4. How do you run a stage only on some branches?
5. What does `Does not meet criteria` in a scan log mean?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 15, Shared libraries](../15-shared-libraries/README.md).
