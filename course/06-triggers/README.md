# Lesson 06: Triggers

**Time:** 1 hour. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Start builds automatically on a schedule and when the Git repository changes, and
fix the classic "polling never starts" problem.

## The idea

A **trigger** decides when a build starts. Common ones:

| Trigger | How it works |
|---|---|
| **Manual** | You click Build Now. |
| **`cron`** | A schedule written in **cron syntax**: five fields `minute hour day-of-month month day-of-week`. `H 2 * * *` = once a day around 02:00. `H` ("hash") lets Jenkins pick a stable minute so jobs do not all start at the same instant. |
| **`pollSCM`** | Every so often Jenkins asks Git "anything new?" and builds only if yes. `* * * * *` = every minute (good for a lab; every 5 minutes or more in real life). |
| **Webhook** | The Git host calls Jenkins the moment someone pushes. Faster and cheaper than polling, but the host must be able to reach Jenkins (not possible for `localhost`; see Troubleshooting). |

Triggers written inside the Jenkinsfile (`triggers { ... }`) are registered
**when a build of the job runs**. Jenkins cannot read the file before it has run
it at least once.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): `pollSCM('* * * * *')` and `cron('H 2 * * *')`.

## Steps

1. Create job `triggers-demo`: **Pipeline script from SCM**, URL as before,
   branch `*/lab`, **Script Path** `course/06-triggers/Jenkinsfile`. **Save**.
2. **Do not click Build Now yet.** Make a small committed change:

   **Linux / macOS:**
   ```bash
   echo "# change 1" >> course/app/calc.py
   git commit -am "change 1"
   ```
   **Windows (PowerShell):**
   ```powershell
   Add-Content course/app/calc.py "# change 1"
   git commit -am "change 1"
   ```
   Wait two minutes. Nothing happens: the job has never run, so Jenkins does not
   know it should poll.
3. Now click **Build Now** once and wait for it to finish (**#1**).
4. Make another committed change (`# change 2`). Wait up to a minute.
5. A new build **#2** starts by itself. Open its **Console Output**, and the job's
   **Git Polling Log** (left menu).

## Expected output

Build #2 starts with:

```text
Started by an SCM change
```

and the **Git Polling Log** ends with:

```text
Found 1 remote heads on file:///repos/learn-jenkins
[poll] Latest remote head revision on refs/heads/lab is: f20bed52fb9b...
Done. Took 30 ms
Changes found
```

(Real run. The hash differs for you.)

## Break it

1. **No first build.** Delete the job, create it again, never build it, commit a
   change, wait 3 minutes. How many builds do you have?
2. **Wrong branch.** Switch to another branch (`git switch -c other`), commit a
   change there, and wait. Does the job build? Why not? (Switch back with
   `git switch lab`.)

## Troubleshooting: "polling does not start"

Go through this list in order.

| Check | Fix |
|---|---|
| Has the job run **at least once**? | Triggers in a Jenkinsfile are registered only after a build. Click Build Now once. |
| Is the trigger really in the job? | Job page -> **Configure**: there should be a **Poll SCM** (or "Build Triggers") entry; for Jenkinsfile triggers, check the log of the last build for errors in the `triggers` block. |
| Is it the right branch? | Polling only looks at the branch(es) in **Branches to build**. A commit on `other` does nothing. |
| Is the change **committed** (and pushed, for a remote)? | Polling sees Git, not your editor. |
| What does the polling log say? | Job page -> **Git Polling Log**. If it says `No changes`, Git has nothing new for that branch. An error there (URL, credentials) means polling itself is failing. |
| Is the cron expression valid? | `* * * * *` has 5 fields. Jenkins warns in **Configure** about odd ones. |
| Does a webhook never arrive? | A hosting site cannot reach `localhost`. Use polling for local labs, or a tunnel/reverse proxy in real setups. |
| Builds start twice or too often | You have both webhook and polling, or `* * * * *` on a big repo. Use `H/5 * * * *` or webhooks. |
| Very recent change not built yet | Polling runs on a timer (here once a minute) and Jenkins also waits a short **quiet period** before starting. Wait a little longer. |

## Quiz

1. When does Jenkins learn about a trigger written in the Jenkinsfile?
2. What does `H 2 * * *` mean, and why use `H`?
3. Polling vs webhook: which is faster, and which works for `localhost`?
4. Where do you look to see why polling did not build?
5. A commit on branch `other` does not start your job. Why?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 07, Artifacts and test reports](../07-artifacts-and-reports/README.md).
