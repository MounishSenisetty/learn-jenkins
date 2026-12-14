# Lesson 13: Answers

1. It waits until the `timeout` expires (if there is one) and then ends `ABORTED`;
   without a `timeout` it waits forever.
2. So a forgotten question does not block an executor or the next deployment forever.
3. Two builds of the same job running at the same time (the second waits in the queue).
4. The top-level `agent any` allocates a node for the whole pipeline, including the wait.
5. `input ... submitter: 'user1,user2'`, together with Jenkins permissions.

## Break it

1. After 10 seconds the log shows (real run):
   ```text
   Cancelling nested steps due to timeout
   Stage "Deploy" skipped due to earlier failure(s)
   aborted branch ... (your post message)
   Timeout has been exceeded
   Finished: ABORTED
   ```
2. With `disableConcurrentBuilds()` the second build stays in the queue (real message:
   `Build #3 is already in progress`) until the first
   finishes or is approved/aborted. Without it, both run and could both deploy.
