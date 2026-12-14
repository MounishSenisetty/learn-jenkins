# Lesson 12: Answers

1. The `docker` command (client) on its `PATH`, and permission to use a running
   Docker daemon (usually the `docker.sock` socket).
2. Whoever can use the socket can start containers that mount the host's files and
   run as root: it is root access to the machine.
3. Client missing: `docker: not found` (exit 127). No permission: `permission denied
   while trying to connect to the Docker daemon socket`. (Daemon not running:
   `failed to connect to the docker API ... check if ... the daemon is running`.)
4. Jenkins starts a container from that image on a node and runs the pipeline's
   steps inside it, then removes the container.
5. Give the node a label such as `docker` and use `agent { label 'docker' }`
   (or `docker { label 'docker' ... }`).

## Break it

1. Real log from the lab: the agent has no client:
   ```text
   + docker inspect -f . python:3.12-slim
   .../script.sh.copy: 1: docker: not found
   ERROR: script returned exit code 127
   ```
   Fix: install Docker on that node, or restrict the stage to the node with the label `docker`.
2. Real output:
   `permission denied while trying to connect to the Docker daemon socket at unix:///var/run/docker.sock: ... connect: permission denied`.
   Fix: add the Jenkins user's group (`--group-add <gid of the socket>`).
3. Real output:
   `failed to connect to the docker API at unix:///var/run/docker.sock; check if the path is correct and if the daemon is running: dial unix ... connect: no such file or directory`.
   Fix: start Docker.
