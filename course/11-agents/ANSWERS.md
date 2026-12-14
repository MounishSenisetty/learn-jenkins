# Lesson 11: Answers

1. Builds run arbitrary code. On the controller that code could read secrets and
   Jenkins' own data and could take Jenkins down. Agents isolate the risk.
2. It waits for a node that has the label `python` and a free executor, then runs
   the stage there.
3. Correct the label in the Jenkinsfile if it has a typo; or add the label to a node;
   or bring the node that has it online.
4. The agent runs `git clone` itself. If the address only works from the
   controller (a local path, `localhost`), the agent fails.
5. A bug or malicious script would run with full power over the machine.

## Break it

1. The console shows (real run):
   ```text
   Still waiting to schedule task
   There are no nodes with the label ‘gpu’
   ```
   and it never ends by itself. The queue lists the item with that reason. Stop it and
   restore `label 'python'`.
2. With the only `python` node offline the build waits too (the label exists, but no
   online node carries it). Starting the agent again lets it continue.
