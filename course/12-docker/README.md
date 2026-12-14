# Lesson 12: Docker in pipelines

**Time:** 1 hour 30 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md), Docker installed.

## Goal

Build and run a Docker image from a pipeline, run a pipeline *inside* a container,
and fix the "Docker not found" family of errors.

## The idea

**Docker** packages an app and everything it needs into an **image**; a running
copy is a **container**. A **Dockerfile** is the recipe for an image. In CI, Docker
gives you a clean, repeatable build environment and lets you ship the result.

Jenkins does not contain Docker. A build step that runs `docker ...` needs, on the
**node that runs the step**:

1. the **`docker` command** (the client) installed and on its `PATH`;
2. permission to talk to a **Docker daemon** (the server that does the work), usually
   through the socket `/var/run/docker.sock`.

> **Safety.** Letting a container use the host's `docker.sock` is the same as giving
> it root on that machine. Do this **only on your own personal or disposable
> machine**. The official Jenkins guide uses a separate Docker-in-Docker
> container (`docker:dind`) instead; see
> <https://www.jenkins.io/doc/book/installing/docker/>.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): check Docker, build `course/app/Dockerfile`, run it, remove it.
- [`Jenkinsfile.docker-agent`](Jenkinsfile.docker-agent): run the tests inside a `python:3.12-slim` container.
- The image recipe: [`../app/Dockerfile`](../app/Dockerfile).

## Steps (Docker option, Linux host)

1. Recreate the Jenkins container with the Docker socket and its group. The
   volume keeps all your Jenkins data:
   ```bash
   docker rm -f jenkins
   docker run -d --name jenkins --network jenkins-lab -p 8080:8080 \
     -v jenkins_home:/var/jenkins_home \
     -v "$PWD:/repos/learn-jenkins:ro" \
     -v /var/run/docker.sock:/var/run/docker.sock \
     --group-add "$(stat -c %g /var/run/docker.sock)" \
     learn-jenkins-controller
   ```
   `--group-add` lets the non-root `jenkins` user use the socket.
   *(macOS and Windows with Docker Desktop: the socket's permissions inside the VM
   differ and were not tested here. If you get `permission denied`, use the
   `docker:dind` setup from the official guide.)*
2. Check: `docker exec jenkins docker version`. You should see Client **and** Server.
3. Job `docker-demo` (**Pipeline script from SCM**, `*/lab`, Script Path
   `course/12-docker/Jenkinsfile`). **Build Now**.
4. For the second file you need a node with the label `docker`: **Manage Jenkins ->
   Nodes -> Built-In Node -> Configure**, set **Labels** to `docker`. Then create
   job `docker-agent-demo` with Script Path `course/12-docker/Jenkinsfile.docker-agent`
   and build it.

If Jenkins runs natively (not in Docker), install Docker on that machine and add the
Jenkins user to the `docker` group (`sudo usermod -aG docker jenkins`, then restart Jenkins).

## Expected output

`docker-demo` (trimmed):

```text
+ docker version --format client {{.Client.Version}}, server {{.Server.Version}}
client 26.1.5+dfsg1, server 29.9.3
+ docker build -t calc-lab:1 course/app
Step 1/4 : FROM python:3.12-slim
...
Successfully tagged calc-lab:1
+ docker run --rm calc-lab:1 multiply 6 7
42.0
+ docker rmi calc-lab:1
Untagged: calc-lab:1
Finished: SUCCESS
```

(Version numbers differ. A `DEPRECATED: The legacy builder` note is harmless.)

`docker-agent-demo`:

```text
Ran 5 tests in 0.000s
OK
$ docker stop --time=1 <container id>
$ docker rm -f --volumes <container id>
Finished: SUCCESS
```

## Break it

Reproduce the three classic errors:

1. **`docker: not found`.** In `Jenkinsfile.docker-agent` change `label 'docker'` to `label 'python'` (the practice agent from lesson 11, which has no Docker) and build. Put the label back afterwards.
2. **Permission denied.** Start a Jenkins container *without* `--group-add`.
   Run any `docker` command in it.
3. **Daemon not running.** Stop the Docker service (or Docker Desktop) and build.

## Troubleshooting: Docker not found by Jenkins

| Symptom | Cause and fix |
|---|---|
| `docker: not found` / `docker: command not found` (exit 127) | The node running the step has no `docker` client, or it is not on Jenkins' `PATH`. **Check on that node, as the Jenkins user:** `which docker`. Install it; for a Jenkins container use an image that includes the Docker CLI (our lab image does). On macOS, Jenkins started as a service may not see `/usr/local/bin` or `/opt/homebrew/bin`: add it with `environment { PATH = "/usr/local/bin:${env.PATH}" }` or in **Manage Jenkins -> System -> Global properties**. Or use `agent { label 'docker' }` to pick a node that has Docker. |
| `permission denied while trying to connect to the Docker daemon socket at unix:///var/run/docker.sock` | The Jenkins user may not use the socket. Add it to the socket's group (`--group-add` for containers, `usermod -aG docker jenkins` natively), then **restart** Jenkins. |
| `failed to connect to the docker API at unix:///var/run/docker.sock; check if the path is correct and if the daemon is running` / `Cannot connect to the Docker daemon` | The daemon is not running, or the socket is not mounted into the Jenkins container (`-v /var/run/docker.sock:/var/run/docker.sock`). Start Docker. |
| `docker: not found` only inside `agent { docker { ... } }` | The *label* node lacks the client. Put `label 'docker'` in the `docker { }` block. |
| Windows: `error during connect ... pipe` | Docker Desktop is not running, or it is in Windows-containers mode. |
| `toomanyrequests: You have reached your pull rate limit` | Docker Hub limits anonymous pulls. Wait, log in (`docker login` with a credential), or use a mirror. |
| Files in the workspace owned by root after a container ran | The container wrote as root. Run with `-u $(id -u):$(id -g)` or set up the image user. |

## Quiz

1. What two things must a node have before a pipeline can run `docker build`?
2. Why is mounting `docker.sock` risky?
3. Which error text means "the client is missing" and which means "no permission"?
4. What does `agent { docker { image 'python:3.12-slim' } }` do?
5. How do you make sure a stage runs on a node that has Docker?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 13, Approvals and deployment](../13-approvals-and-deployment/README.md).
