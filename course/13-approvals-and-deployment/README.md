# Lesson 13: Approvals and deployment

**Time:** 1 hour 15 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Stop a pipeline before a risky step and wait for a person to approve it, with a time
limit, and keep deployments from overlapping.

## The idea

**Deployment** means putting a new version where it is used. It is risky, so many
teams add a **human approval**: the pipeline pauses at an **`input`** step and shows
a button (here **Deploy**). If someone chooses **Abort**, or nobody answers before the
`timeout`, the build ends as `ABORTED` and the deploy never happens.

In this lesson the "deployment" is only a copy of a zip file into a local folder,
`demo-server`, so it is safe to practise.

Good habits shown in the Jenkinsfile:

- `disableConcurrentBuilds()`: two builds must not deploy at the same time.
- `timeout` around `input`: an unanswered question must not wait forever.
- `post { aborted { ... } }`: say clearly that nothing was deployed.

> **Waiting costs an executor.** With a top-level `agent any`, the build holds one
> executor while it waits for the click. For long waits use `agent none` at the top,
> put `agent` only on the stages that need a node, and keep the approval stage
> without one (pass files with `stash`/`unstash` or artifacts).
> Also limit *who* may approve: `input message: '...', submitter: 'alice,bob'`.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): test, package, approval, deploy.
- [`deploy.py`](deploy.py): the pretend deployment.

## Steps

1. Job `deploy-demo` (**Pipeline script from SCM**, `*/lab`, Script Path
   `course/13-approvals-and-deployment/Jenkinsfile`). **Build Now**.
2. Open the running build. The stage **Approval** shows *Paused for Input*. Open
   the build page (or the console) and click **Deploy** (or **Proceed**).
3. Run it again and click **Abort** this time.

## Expected output

Approve:

```text
Timeout set to expire in 2 min 0 sec
Deploy to the demo folder?
Deploy or Abort
Approved by <your username>
+ python3 course/13-approvals-and-deployment/deploy.py course/app/dist/calc-1.0.0.zip demo-server
deployed calc-1.0.0.zip to demo-server
Finished: SUCCESS
```

Abort:

```text
Rejected by <your username>
Stage "Deploy" skipped due to earlier failure(s)
Nobody approved in time, or someone clicked Abort. Nothing was deployed.
Finished: ABORTED
```

## Break it

1. **Let it time out.** Change `time: 2` to `time: 10, unit: 'SECONDS'`, commit,
   build and do not click. What is the result?
2. **Two builds at once.** Start two builds quickly. What does the second one do while
   the first waits for approval? Remove `disableConcurrentBuilds()` and try again.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Cannot find the Deploy button | Open the build page directly (**#N**); or in the stage view click the paused stage. You need permission to build (lesson 16). |
| The build waits forever | No `timeout` around `input`. Add one. |
| `ABORTED` and you did nothing | The timeout expired. Look for `Cancelling nested steps due to timeout` / `Timeout has been exceeded`. |
| The zip is missing at the Deploy step | The workspace was cleaned or a different node ran the stage. Use one node, or `stash`/archive the file. |
| Builds pile up in the queue | An approval is waiting and `disableConcurrentBuilds()` holds the rest. Approve or abort the old one. |
| Anyone can approve | Add `submitter`, and lock permissions down (lesson 16). |

## Quiz

1. What happens to the build if nobody answers the `input`?
2. Why wrap `input` in `timeout`?
3. What does `disableConcurrentBuilds()` prevent?
4. Why does waiting at `input` cost an executor in this Jenkinsfile?
5. How can you limit who may approve?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 14, Multibranch pipelines](../14-multibranch/README.md).
