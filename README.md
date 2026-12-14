# Learn Jenkins from zero

A hands-on course for people who have never used Jenkins. You start with the
basic ideas (what CI/CD is, what a Jenkins "controller" and "agent" are) and
finish by building, debugging, securing and maintaining real pipelines.

Everything runs on your own computer. You do not need a company account, a
cloud account, or any paid software.

## Who this is for

- You can use a computer and type commands in a terminal, but you have never
  used Jenkins (or any CI tool).
- You do **not** need to know Python, Groovy, Docker or Git in advance. The
  course explains each one when you first need it.

## What you will learn

By the end you can:

- explain CI/CD, controller, agent, job, workspace and pipeline in plain words
- install Jenkins on Linux, macOS, Windows, or in Docker
- write a `Jenkinsfile` and run it from Git
- build and test an app, publish test reports, and keep build files
- start builds on a schedule, on Git changes, or by hand with parameters
- keep passwords out of logs, run steps in parallel, and use Docker in builds
- ask a human to approve a deployment
- build every branch automatically, and reuse code with shared libraries
- lock Jenkins down, back it up, restore it, and upgrade it
- find the cause when a build is stuck, red, or never starts

## What you need

| Need | Notes |
|---|---|
| A computer with **Linux, macOS or Windows 10/11** | 8 GB of memory is comfortable; 4 GB works for most lessons |
| About **10 GB** free disk space | Mostly Docker images |
| **Git** | Installed in [lesson 00](course/00-basics/README.md) |
| **Python 3.9 or newer** | Only to run the tiny example app |
| **Docker** (Docker Desktop on macOS/Windows) | Recommended. It is the easiest way to run Jenkins. A non-Docker install is also explained |
| A web browser and a text editor | Any will do |

Use **your own computer or a disposable one** (a virtual machine, a spare
machine). Never practise on a shared or company server. Never run Jenkins or its
agents as `root` or Administrator.

## How long it takes

About **25 to 30 hours** in total. Each lesson is 45 to 120 minutes. The final
project takes 3 to 4 hours. Do one or two lessons per sitting.

## Lesson order

Do them in order. Each lesson says which earlier lessons it needs.

| # | Lesson | Time | You will be able to |
|---|---|---|---|
| 00 | [Basics](course/00-basics/README.md) | 1.5 h | Explain the words used in the rest of the course |
| 01 | [Set up Jenkins](course/01-setup/README.md) | 1.5 h | Run Jenkins and sign in |
| 02 | [First pipeline](course/02-first-pipeline/README.md) | 0.75 h | Run a build and read its log |
| 03 | [Stages](course/03-stages/README.md) | 1 h | Structure a pipeline |
| 04 | [Jenkinsfile from Git](course/04-jenkinsfile-from-git/README.md) | 1 h | Keep the pipeline in Git; fix URL and private-repo errors |
| 05 | [Build and test](course/05-build-and-test/README.md) | 1 h | Fail a build on a test; spot a script that never runs |
| 06 | [Triggers](course/06-triggers/README.md) | 1 h | Start builds on a schedule or on change; fix polling that never starts |
| 07 | [Artifacts and test reports](course/07-artifacts-and-reports/README.md) | 1 h | Keep files and show test results |
| 08 | [Credentials](course/08-credentials/README.md) | 1.25 h | Use secrets without leaking them |
| 09 | [Parameters](course/09-parameters/README.md) | 1 h | Build with user input, safely |
| 10 | [Parallel stages](course/10-parallel-stages/README.md) | 1 h | Run work side by side |
| 11 | [Agents](course/11-agents/README.md) | 1.5 h | Add an agent; fix a build stuck on a missing label |
| 12 | [Docker in pipelines](course/12-docker/README.md) | 1.5 h | Build and run containers; fix "Docker not found" |
| 13 | [Approvals and deployment](course/13-approvals-and-deployment/README.md) | 1.25 h | Add a human approval before deploy |
| 14 | [Multibranch pipelines](course/14-multibranch/README.md) | 1.25 h | Build every branch automatically |
| 15 | [Shared libraries](course/15-shared-libraries/README.md) | 1.5 h | Reuse pipeline code |
| 16 | [Security](course/16-security/README.md) | 2 h | Lock Jenkins down |
| 17 | [Backup and restore](course/17-backup-and-restore/README.md) | 1.25 h | Back up and restore Jenkins |
| 18 | [Upgrades](course/18-upgrades/README.md) | 1.25 h | Upgrade safely and roll back |
| FP | [Final project](course/final-project/README.md) | 3-4 h | Do it all yourself (no solution shown up front) |

## How each lesson is laid out

Every lesson folder has:

- `README.md`: the goal, a plain explanation, exact steps, expected output, a
  "Break it" exercise, troubleshooting, and a short quiz
- `ANSWERS.md`: quiz answers and the fix for the "Break it" exercise. Try first!
- the runnable files (usually a `Jenkinsfile`)

Commands that differ by system are shown for **Linux / macOS (bash)** and
**Windows (PowerShell)**.

## Verification

Read [course/VERIFICATION.md](course/VERIFICATION.md) to see what was tested
on a real Jenkins, and what could not be tested.

## About the files at the top of this repository

`Jenkinsfile`, `app.py`, `test_app.py` and `Dockerfile` in the repository root
are the original demo pipeline. The course does not change them. The course lives
in the `course/` folder and uses its own example app in `course/app/`.

Tested with Jenkins **2.580.3 (LTS)** and Java 21. Jenkins needs Java 21 or newer;
check the [official docs](https://www.jenkins.io/doc/book/installing/) for newer
versions.
