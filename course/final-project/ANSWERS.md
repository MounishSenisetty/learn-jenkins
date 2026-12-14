# Final project: Answers

## Quiz

1. The **log** (is there a `+ command` line for the check? any `skipped due to when
   conditional`?), the **Jenkinsfile** (is the script referenced at all, is a `when`
   always false?), and the **stage view / test report** (count of tests, `Ran 0 tests`).
2. With a top-level `agent` the whole pipeline holds one node (and executor), and a stage
   asking for the same label again can deadlock; with `agent none` each stage takes a
   node only while it runs, and an approval stage holds none while it waits.
3. `credentials.xml` **and** the keys: `secrets/` and `secret.key`.
4. `Still waiting to schedule task` with `There are no nodes with the label ‘...’`
   (missing label), or `Waiting for next available executor on ‘<node>’` (no free
   executor). (A plain `[Pipeline] node` with nothing after also means no node is available.)
5. A user could type shell syntax (`;`, `&&`) that the shell executes: command
   injection (lesson 09).

## Worked solutions

Only after you have tried:

- Part A: [`solution/Jenkinsfile`](solution/Jenkinsfile) (read its comments)
- Part B: [`solution/SOLUTION.md`](solution/SOLUTION.md) and [`solution/broken-fixed.Jenkinsfile`](solution/broken-fixed.Jenkinsfile)
- Part C: lesson 16 (permissions, checklist) and lesson 17 (backup and restore)
