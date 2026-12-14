# Lesson 02: Answers

1. `pipeline`, `agent`, `stages`, `stage` (with `steps` inside the stage).
   Nesting: `pipeline { agent ...; stages { stage('x') { steps { ... } } } }`.
2. Run on any node that has a free executor.
3. `echo` prints text. `sh` runs a Linux/macOS shell command (`bat` is Windows).
4. A shell command Jenkins is about to run, printed so you can see it.
5. In the job's **workspace** folder on the node, for example
   `/var/jenkins_home/workspace/hello-pipeline`.

## Break it

1. Jenkins refuses to run the script and shows a Groovy compile error such as
   `WorkflowScript: 6: unexpected char: ...` or `unterminated string`. The number
   after `WorkflowScript:` is the line number in your script. The build never
   starts, so it fails in under a second with `Finished: FAILURE`.
2. `sh 'exit 3'` makes the step fail: the log shows `+ exit 3`, then
   `ERROR: script returned exit code 3`, and the result is `FAILURE` (red).
   Exit code 0 = success, anything else = failure.
