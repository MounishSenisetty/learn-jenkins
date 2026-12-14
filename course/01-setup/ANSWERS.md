# Lesson 01: Answers

1. In **`JENKINS_HOME`**: `/var/jenkins_home` in Docker, or the folder you set
   (or the package default, such as `/var/lib/jenkins` on Linux).
2. A build runs commands. A mistake or a malicious script running as root or
   Administrator could damage or take over the whole machine. A normal user can
   only harm its own files.
3. It stores Jenkins' data in a Docker volume named `jenkins_home`, so the data
   survives when the container is removed.
4. Jenkins reads the Git repository, not your editor. Git only contains
   **committed** changes.
5. `8080`.

## Break it

1. The browser shows "This site can't be reached". After you start Jenkins
   again, it asks you to sign in with the same user, because settings live in
   the volume, not in the container.
2. Everything is still there. Without the volume, the data lived inside the
   container and `docker rm` would have deleted it: a new empty Jenkins with the
   setup wizard.
