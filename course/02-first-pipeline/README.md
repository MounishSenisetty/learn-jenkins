# Lesson 02: Your first pipeline

**Time:** 45 minutes. **Needs:** [Lesson 01](../01-setup/README.md) (Jenkins running).

## Goal

Create a Pipeline job, run it, and read the build log.

## The idea

A **Pipeline** is a job whose recipe is a small program. It is written in the
**Pipeline syntax** (a language based on **Groovy**, which looks a bit like
Java). The recipe has this shape:

```groovy
pipeline {            // everything lives inside "pipeline"
    agent any         // "agent" says WHERE to run: any available node
    stages {          // a list of stages
        stage('Name') {
            steps {   // the actions of this stage
                echo 'text'
            }
        }
    }
}
```

This is called **Declarative Pipeline**. A **step** is one action. `echo` prints
text. `sh` runs a shell command on Linux/macOS. `bat` runs a command on Windows.
`isUnix()` tells you which kind of system you are on, so one file can work on all.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): the pipeline you will paste into Jenkins.

## Steps

1. Open Jenkins (<http://localhost:8080>) and sign in.
2. Click **New Item**. Name it `hello-pipeline`, choose **Pipeline**, click **OK**.
3. Scroll down to the **Pipeline** section. Keep **Definition** as
   **Pipeline script**.
4. Copy all of [`Jenkinsfile`](Jenkinsfile) into the **Script** box.
5. Click **Save**.
6. Click **Build Now** (left menu).
7. Under **Builds** (bottom left) click the new build, **#1**.
8. Click **Console Output**.

## Expected output

The page shows a green tick and a log like this (the date will differ; on
Windows you see the `bat` branch):

```text
Started by user <your username>
[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins in /var/jenkins_home/workspace/hello-pipeline
[Pipeline] stage
[Pipeline] { (Hello)
[Pipeline] echo
Hello from Jenkins!
[Pipeline] sh
+ echo Shell: sh (Linux or macOS)
Shell: sh (Linux or macOS)
+ date
Mon Dec 14 07:51:10 UTC 2026
...
[Pipeline] End of Pipeline
Finished: SUCCESS
```

Read it from the top:

- `Started by user ...`: what **triggered** the build.
- `Running on Jenkins in /var/.../workspace/hello-pipeline`: the node
  (here the controller's built-in node) and the **workspace** folder.
- `+ echo ...`: Jenkins prints each shell command with a leading `+`.
- `Finished: SUCCESS`: the **result**.

On the job page, the **Stage View** shows one box named **Hello**.

## Break it

1. Click **Configure**, and in the script change `echo 'Hello from Jenkins!'` to
   `echo 'Hello from Jenkins!` (delete the closing quote). Save and **Build Now**.
   Read the red error. What does it tell you? How did you find the line?
2. Fix the quote. Now change `sh 'echo ...; date'` to `sh 'exit 3'`. What result
   and error message do you get?

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `No such DSL method 'pipeline'` or nothing runs | The **Pipeline** plugin is missing. Install "Pipeline" (Manage Jenkins -> Plugins). The lab Docker image already has it. |
| Build waits: "Waiting for next available executor" | No free executor. Check **Manage Jenkins -> Nodes**: the built-in node needs at least 1 executor (see [lesson 11](../11-agents/README.md) and [16](../16-security/README.md)). |
| `WorkflowScript: 5: unexpected token` | A typo in the script (missing quote, bracket). The message gives a line number. |
| `bat` fails on Linux, `sh` fails on Windows | Use the `isUnix()` pattern from the Jenkinsfile. |

## Quiz

1. What are the four words that must appear (in this order of nesting) in the
   smallest Declarative Pipeline?
2. What does `agent any` mean?
3. Which step prints text? Which runs a Linux/macOS shell command?
4. In the log, what does a line starting with `+` mean?
5. Where does the build run its files?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 03, Stages](../03-stages/README.md).
