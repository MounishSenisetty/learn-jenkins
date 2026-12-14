# Lesson 11: Agents and labels

**Time:** 1 hour 30 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Add a second computer (an **agent**) to Jenkins, send work to it with a **label**,
and fix a build that waits forever for a label nobody has.

## The idea

So far everything ran on the **built-in node**, the controller itself. That is fine
for a lab and wrong for real use: builds run arbitrary code, and you do not want it
next to your Jenkins data and secrets. Real setups run builds on **agents**.

- An agent connects to the controller. The **inbound** way: the agent starts, dials
  the controller and says "I am `lab-agent`, here is my secret". It only needs to
  reach the controller, not the other way round. **WebSocket** is the simple
  transport for this (it uses the normal web port).
- A **label** is a tag on a node, like `python` or `windows`. A pipeline says
  `agent { label 'python' }` and Jenkins waits for a node with that label and a free
  executor.
- The agent clones the repository **itself**, so the Git URL must work *from the
  agent* (not only from the controller).

> **Safety.** Agent exercises use a container or a personal/disposable machine,
> and the agent runs as an **ordinary user, never root**. The practice agent image
> runs as the user `jenkins` (uid 1000).

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): one stage anywhere, one stage on label `python`.
- [`agent/Dockerfile`](agent/Dockerfile): a practice agent with Python and Git.

## Steps (Docker)

1. Build the agent image (from the repository root):
   ```bash
   docker build -t learn-jenkins-agent course/11-agents/agent
   ```
2. In Jenkins: **Manage Jenkins -> Nodes -> New Node**. Name `lab-agent`, choose
   **Permanent Agent**, **Create**. Then set:
   - **Remote root directory:** `/home/jenkins/agent`
   - **Labels:** `python`
   - **Launch method:** *Launch agent by connecting it to the controller*
   - **Save**.
3. Click the new node `lab-agent`. Jenkins shows the agent command (a `java -jar agent.jar
   -url ... -secret <long hex string> -name "lab-agent" -webSocket ...` line for Unix and
   Windows). Copy the **secret** from it. `-webSocket` means the agent connects over the
   normal web port; the Docker variable `JENKINS_WEB_SOCKET=true` below does the same.
4. Start the agent container (replace `<secret>` with the copied value; the secret
   is like a password: do not post it):

   **Linux / macOS:**
   ```bash
   docker run -d --name lab-agent --network jenkins-lab \
     -v "$PWD:/repos/learn-jenkins:ro" \
     -e JENKINS_URL=http://jenkins:8080 -e JENKINS_AGENT_NAME=lab-agent \
     -e JENKINS_SECRET=<secret> -e JENKINS_WEB_SOCKET=true \
     learn-jenkins-agent
   ```
   **Windows (PowerShell):**
   ```powershell
   docker run -d --name lab-agent --network jenkins-lab `
     -v "${PWD}:/repos/learn-jenkins:ro" `
     -e JENKINS_URL=http://jenkins:8080 -e JENKINS_AGENT_NAME=lab-agent `
     -e JENKINS_SECRET=<secret> -e JENKINS_WEB_SOCKET=true `
     learn-jenkins-agent
   ```
5. Reload **Manage Jenkins -> Nodes**: `lab-agent` is online. Its log (`docker logs lab-agent`)
   ends with `INFO: Connected`.
6. New job `agents-demo` (**Pipeline script from SCM**, `*/lab`, Script Path
   `course/11-agents/Jenkinsfile`). **Build Now**.

**Not using Docker?** On a disposable machine, as a normal user with Java 21, run the two
commands shown on the node page (`curl -sO .../jnlpJars/agent.jar`, then
`java -jar agent.jar -url ... -secret ... -name "lab-agent" -webSocket -workDir ...`). Give the agent
its own copy of the repository path or use a Git server URL.

## Expected output

```text
Running on Jenkins in /var/jenkins_home/workspace/agents-demo
Running on node: built-in
Running on lab-agent in /home/jenkins/agent/workspace/agents-demo
Running on node: lab-agent
+ python3 -c import getpass, os; print('user:', getpass.getuser()); print('is root:', ...)
user: jenkins
is root: False
Finished: SUCCESS
```

Stage 1 ran on the built-in node; stage 2 ran on `lab-agent` as a normal user.

## Break it

1. **Missing label.** Change `label 'python'` to `label 'gpu'`, commit, build. Watch the
   console and the **Build Queue** (left of the dashboard). How long does it wait?
   Stop it with the red X. Restore the label.
2. **Agent offline.** `docker stop lab-agent`, build again. What does it wait for?
   Start it again: `docker start lab-agent`.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Console: `Still waiting to schedule task` / `There are no nodes with the label ‘gpu’` | **A build stuck on a missing agent label.** No node has that label. Check the label spelling (case matters), the node's **Labels** field, and that the node is **online**. Fix the label or add it to a node. A build can wait forever; give long waits a `timeout`. |
| Log stops at `[Pipeline] node` with nothing after | No executor is free: the controller has 0 executors and no agent is online, or all executors are busy. Bring an agent online. |
| Node shows offline, agent log: `Failed to connect` / `404` / `403` | Wrong `JENKINS_URL`, wrong node name, or the secret does not match. Copy them again from the node page. Inside Docker use the container name (`http://jenkins:8080`), not `localhost`. |
| `ERROR: Error cloning remote repo` ... `'/repos/learn-jenkins' does not appear to be a git repository` (on the agent) | The path exists on the controller but **not on the agent**. Mount the repo into the agent container (`-v ... :/repos/learn-jenkins:ro`) or use a Git server URL. |
| `fatal: detected dubious ownership in repository` (on the agent) | The mounted folder belongs to another user. Lab fix: `git config --system --add safe.directory '*'` (already set in the practice agent image). Real servers: fix the owner instead. |
| Log says `Waiting for next available executor on ‘lab-agent’` and never moves on | **Executor deadlock.** A pipeline-level `agent { label 'python' }` holds the node's only executor for the whole run, and a *stage* then asks for the same label again, so it waits for itself. Use `agent none` at the top and give each stage its own `agent`, or add executors. (Seen in a real test run.) |
| `python3: not found` | The agent has no Python. Install it on the agent (or use a Docker agent, lesson 12). |
| Agent keeps disconnecting | Network sleep or proxy killing long connections; WebSocket through some proxies needs special settings. |

## Quiz

1. Why not run all builds on the built-in node?
2. What does `agent { label 'python' }` do?
3. A build prints `There are no nodes with the label ‘gpu’`. List two possible fixes.
4. Why does the agent need to be able to reach the Git URL?
5. Why must an agent never run as root?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 12, Docker in pipelines](../12-docker/README.md).
