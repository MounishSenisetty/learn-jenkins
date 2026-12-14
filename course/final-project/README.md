# Final project

**Time:** 3 to 4 hours. **Needs:** all lessons 00 to 18.

## Goal

Show that you can **build, debug, secure and maintain** a real pipeline on your own.
There is no step-by-step guide here. Use what you learned, the lesson files, the
console log and the official docs (<https://www.jenkins.io/doc/>).

> **Rules.** Do not open the `solution/` folder or `ANSWERS.md` until you have finished
> all three parts or are really stuck. A struggle with a red build is the practice.
> Work on a branch (`lab`), use your lab Jenkins, invent all passwords and tokens, and
> never run Jenkins or an agent as root.

## The app

[`starter/`](starter/) holds **wordstats**, a tiny Python tool that counts words
(standard library only), with tests and helper scripts:

| File | What it is |
|---|---|
| `wordstats.py`, `test_wordstats.py` | The app and its tests |
| `run_tests.py` | Runs the tests and writes a JUnit XML report |
| `package.py` | Makes `dist/wordstats-0.1.0.zip` |
| `check_docs.py` | Exits with an error unless `README.md` has a `## Usage` section |
| `deploy.py` | A pretend deployment: copies a file into a folder |
| `Dockerfile` | Builds an image for the app |

Try it by hand first:

```bash
cd course/final-project/starter
python3 run_tests.py
python3 wordstats.py "to be or not to be"
```
(Windows: `python`.)

---

## Part A: Build

Write `course/final-project/starter/Jenkinsfile` so that this **Multibranch Pipeline**
(job name `wordstats`, Script Path `course/final-project/starter/Jenkinsfile`)
meets every requirement. Build it on at least two branches: `lab` and a new
`feature-x`.

| # | Requirement | How you can prove it |
|---|---|---|
| A1 | One job per branch is created by Jenkins itself | Both `lab` and `feature-x` appear after a scan |
| A2 | Commands work on Linux/macOS **and** Windows (one file) | `isUnix()` pattern; read your file |
| A3 | Test, check and package stages run on the agent with label `python`, not on the controller | `Running on lab-agent` in the log |
| A4 | Test results are published as a report **even when tests fail** | Break a test; the report still shows it |
| A5 | A **syntax check** (`python -m py_compile ...`) and the **docs check** run **in parallel**, and stop together on a failure | Stage view; both pass (fix the docs if needed) |
| A6 | A string parameter `TEXT` (default `to be or not to be`) is **validated** (letters, spaces, commas, dots, at most 200 characters) and then given to `wordstats.py` | A bad value fails the build before anything runs |
| A7 | A secret-text credential `final-token` is used in a build step, and **never appears** in the log | Log shows `****` or only its length |
| A8 | The zip is archived and fingerprinted | Artifacts list |
| A9 | A Docker image is built, run once (`one two two`) and removed again, on a node labelled `docker` | Log shows the image tag and no leftover image |
| A10 | Before deploying, a person must **approve**, with a 5-minute limit. Branches named `feature-*` skip approval and deployment | Approve one build; skip on `feature-x` |
| A11 | The deploy step copies the zip into a folder `final-deploy` | Deploy log line |
| A12 | The job checks Git for changes by itself every few minutes | A commit starts a build |
| A13 | Only 10 builds are kept; two builds of a branch never run at once | `options` in the file |

When it is all green, make one deliberate failure (a test, a bad `TEXT`, a typo in
the credential ID) and make sure the log tells you exactly what happened.

---

## Part B: Debug

[`broken/Jenkinsfile`](broken/Jenkinsfile) is a pipeline for the same app with **four
bugs**. Create a job from it (Pipeline script from SCM, branch `lab`, Script Path
`course/final-project/broken/Jenkinsfile`), create a secret-text credential with ID
`final-token` (any made-up text), and make it **truly green** (all checks running,
and passing).

Rules: find each bug **from the log and the Jenkins pages**, fix one at a time, commit,
rebuild. Write down, for each bug, (1) the symptom you saw, (2) the cause, (3) the fix.

*Hint about the lab:* the node labels you created earlier are `python` (the agent) and
`docker` (the controller).

---

## Part C: Secure and maintain

1. **Permissions.** Create a user `dev` who can read jobs and start builds, but cannot
   configure jobs or open the Script Console. Prove it with two requests that return `403`.
2. **Checklist.** Go through the [lesson 16 checklist](../16-security/README.md#the-checklist).
   For each item write `done`, `not needed in a lab` (and why), or `to do`.
3. **Backup and restore.** Back up your Jenkins, restore it into a second Jenkins, and
   show that the `wordstats` job exists and a build that uses `final-token` still
   works there.
4. **(Stretch) Reuse.** Move the `py` helper into the shared library from lesson 15 and
   use it from your Jenkinsfile.

---

## Finished? Self-check

- [ ] Every row of Part A works, shown by a real build
- [ ] Part B is green and you can explain each of the four bugs
- [ ] A secret never appeared in any log, even in a failed build
- [ ] `dev` is limited; the checklist is filled in
- [ ] A restore was tested, not assumed

## Quiz

1. A build is green but one check never ran. Name three places you would look.
2. Why use `agent none` at the top of a pipeline with per-stage agents?
3. What must a restore contain so that credentials still work?
4. A stage waits forever. Which two log messages tell you why?
5. Why must user input be validated before it reaches `sh`?

When you are done (or really stuck), see [ANSWERS.md](ANSWERS.md).
