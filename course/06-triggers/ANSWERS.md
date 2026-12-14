# Lesson 06: Answers

1. Only after a build of that job has run. The first build registers the triggers.
2. Once a day at some minute during hour 02. `H` makes Jenkins choose a fixed
   but spread-out minute, so many jobs do not all start at 02:00 exactly.
3. A webhook is faster (instant). Polling works for `localhost` because Jenkins
   itself asks Git; a hosting site cannot call into `localhost`.
4. The job's **Git Polling Log**.
5. The job polls only the branch(es) in **Branches to build**.

## Break it

1. **Zero builds.** In the real test no build existed after 130 seconds. After one
   manual build, the next commit started a build within about a minute
   ("Started by an SCM change").
2. No build. The job only watches the branch in **Branches to build** (`*/lab`),
   so a commit on `other` is invisible to it. Add the branch to **Branches to
   build**, or use a multibranch job (lesson 14).
