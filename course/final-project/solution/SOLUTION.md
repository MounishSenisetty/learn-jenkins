# Final project: solution notes

**Spoiler warning.** Try Parts A to C first.

## Part A

[`Jenkinsfile`](Jenkinsfile) in this folder meets A1 to A13. It was run as a multibranch
job on Jenkins 2.580.3 with one agent (`python`) and the controller labelled `docker`:

- `main`: all stages green; the build **waited at Approve**; after approval `Deploy`
  printed `deployed wordstats-0.1.0.zip to final-deploy`.
- `feature-x`: all stages green; `Stage "Approve" skipped due to when conditional` and
  `Stage "Deploy" skipped due to when conditional`.
- Report: 4 tests passed; artifact `course/final-project/starter/dist/wordstats-0.1.0.zip`.

Design points: `agent none` + per-stage agents (no executor deadlock, and the approval
waits without holding a node); `stash`/`unstash` carries the zip to the Deploy stage on
another workspace; `when { beforeInput true ... }` is checked **before** the approval is
asked; `beforeAgent true` avoids allocating a node for a skipped stage; the `TEXT`
check uses a regex before the value reaches a shell.

You also need to add a `## Usage` section to `starter/README.md` (see bug 2 below).

## Part B: the four bugs

| # | Symptom | Cause | Fix |
|---|---|---|---|
| 1 | The build sits in the queue; log shows it waiting for a node. | `agent { label 'gpu' }` on the Test stage; no node has the label `gpu`. | Use label `python` (a node that exists and is online). |
| 2 | The build can be **green** while `Docs check` shows `skipped due to when conditional`. | `when { expression { env.BRANCH_NAME == 'main' } }`: in a plain Pipeline job `BRANCH_NAME` is not set, so the stage never runs. After you remove the `when`, the check really runs and **fails**: `README.md has no '## Usage' section`. | Remove the `when`; add a `## Usage` section to `starter/README.md`; commit. |
| 3 | `ERROR: Could not find credentials entry with ID 'final-tokn'` | Typo in the credential ID. | `final-token`. |
| 4 | `docker: not found` (exit 127) in stage `Image`. | The stage runs on the `python` agent, which has no Docker client. | `agent { label 'docker' }` for that stage. |

Order seen in a real run: 1 (waiting), then 3 (error), then 4 (`docker: not found`),
then 2 (green but silently skipped; the nastiest). The fixed file is
[`broken-fixed.Jenkinsfile`](broken-fixed.Jenkinsfile).

## Part C

- `dev`: matrix permissions *Overall/Read, Job/Read, Job/Build* only (lesson 16).
  Creating a job and opening `/script` return `403`.
- Checklist: see lesson 16.
- Backup/restore: lesson 17; restore `secrets/` and `secret.key` or the credential is
  garbage (`token length: 78`, not `19`).
