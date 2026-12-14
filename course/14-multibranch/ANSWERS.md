# Lesson 14: Answers

1. A child pipeline job for each branch (with a Jenkinsfile) it finds.
2. From the branch itself, at the configured Script Path.
3. `env.BRANCH_NAME` (also `BRANCH_NAME`).
4. With `when { branch 'name' }` (a pattern such as `'feature-*'` works; wrap it in `not { }` to invert).
5. The branch was inspected, but the Jenkinsfile was not found, so no job is made for it.

## Break it

1. Real scan log:
   ```text
   Checking branch feature-x
       ‘course/14-multibranch/Jenkinsfil’ not found
     Does not meet criteria
   ```
   (for every branch). **No** branch jobs are created. Fix the Script Path.
2. Nothing until a rescan: click **Scan Multibranch Pipeline Now**, or set a periodic
   scan (**Scan Multibranch Pipeline Triggers**), or a webhook that calls Jenkins.
