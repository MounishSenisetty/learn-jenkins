# Lesson 01: Set up Jenkins

**Time:** 1.5 hours. **Needs:** [Lesson 00](../00-basics/README.md) (Git, terminal, Python).

## Goal

Get a Jenkins **controller** running on your own computer, sign in, and have
the course repository ready for Jenkins to read.

## Pick one way to run Jenkins

| Way | Best for | Needs |
|---|---|---|
| **A. Docker (recommended)** | Everyone. Same steps on Linux, macOS and Windows. Easy to reset. | Docker |
| **B. WAR file** | No Docker. Same steps on every system. You see exactly what runs. | Java 21+ |
| **C. Native package** (Linux package, macOS Homebrew, Windows installer) | Learning how a real server is installed | Java 21+, admin rights to install |

The lessons work with any of them. A few lessons add one extra step for A
(Docker) or B/C; the text says so. If you are unsure, choose **A**.

> **Safety.** Use your own computer or a disposable one. Never run Jenkins as
> `root` or Administrator. The Docker image below runs as an ordinary user.

## Steps (all ways): get the course repository

You need a local copy of this repository. Jenkins will read it, so you will edit
and **commit** files in it. Work on a branch called `lab` so `main` stays clean.

```bash
git clone https://github.com/<owner>/learn-jenkins.git     # use the URL where you found this course
cd learn-jenkins
git switch -c lab
```

(Windows PowerShell: the same commands.) Remember: Jenkins sees **committed**
changes only. After you edit a file, run `git add -A` and `git commit -m "..."`.

## A. Docker

1. Install Docker: **Docker Desktop** on macOS and Windows
   (<https://docs.docker.com/desktop/>), or Docker Engine on Linux
   (<https://docs.docker.com/engine/install/>). Check it:

   ```bash
   docker version
   ```

   You must see both a **Client** and a **Server** section. If the Server
   section says it cannot connect, start Docker Desktop (or the Docker service).

2. From the repository root, build the lab image. It is the official Jenkins
   LTS image plus Python, Git, the Docker command and the plugins this course
   uses. See [`docker/Dockerfile.controller`](docker/Dockerfile.controller).

   ```bash
   docker build -f course/01-setup/docker/Dockerfile.controller -t learn-jenkins-controller course/01-setup/docker
   ```

3. Create a network and a volume. The **network** lets containers find each
   other by name. The **volume** is Docker-managed storage; it holds all Jenkins
   data (`JENKINS_HOME`) so it survives restarts.

   ```bash
   docker network create jenkins-lab
   docker volume create jenkins_home
   ```

4. Start Jenkins. It mounts your clone read-only at `/repos/learn-jenkins`.

   **Linux / macOS (bash):**
   ```bash
   docker run -d --name jenkins --network jenkins-lab -p 8080:8080 \
     -v jenkins_home:/var/jenkins_home \
     -v "$PWD:/repos/learn-jenkins:ro" \
     learn-jenkins-controller
   ```

   **Windows (PowerShell):**
   ```powershell
   docker run -d --name jenkins --network jenkins-lab -p 8080:8080 `
     -v jenkins_home:/var/jenkins_home `
     -v "${PWD}:/repos/learn-jenkins:ro" `
     learn-jenkins-controller
   ```

5. Get the first-time password:

   ```bash
   docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
   ```

In every later lesson the Git URL for your repository is
**`file:///repos/learn-jenkins`**.

Useful Docker commands: `docker logs jenkins` (see output), `docker stop jenkins`,
`docker start jenkins` (stop/start; your data stays in the volume),
`docker rm -f jenkins` (remove the container; the volume stays).

## B. WAR file

1. Install **Java 21 or newer**: Linux `sudo apt install openjdk-21-jre`;
   macOS `brew install openjdk@21`; Windows: Temurin 21 from <https://adoptium.net/>.
   Check: `java -version`.
2. Download the stable WAR and check it (`-L` follows the redirect to a mirror):

   **Linux / macOS:**
   ```bash
   mkdir -p ~/jenkins-lab && cd ~/jenkins-lab
   curl -L -O https://get.jenkins.io/war-stable/2.580.3/jenkins.war
   curl -L https://get.jenkins.io/war-stable/2.580.3/jenkins.war.sha256     # compare with:
   sha256sum jenkins.war          # macOS: shasum -a 256 jenkins.war
   ```
   **Windows (PowerShell):**
   ```powershell
   mkdir $HOME\jenkins-lab; cd $HOME\jenkins-lab
   curl.exe -L -O https://get.jenkins.io/war-stable/2.580.3/jenkins.war
   curl.exe -L https://get.jenkins.io/war-stable/2.580.3/jenkins.war.sha256
   Get-FileHash jenkins.war -Algorithm SHA256
   ```
   The two checksums must match.
3. Run it as **your own user**. `JENKINS_HOME` is where Jenkins keeps its data.
   The `-D...ALLOW_LOCAL_CHECKOUT` flag lets Jenkins read Git repositories from
   folders on your disk (it is blocked by default; this is for learning only).

   **Linux / macOS:**
   ```bash
   export JENKINS_HOME=$HOME/jenkins-lab/home
   java -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true -jar jenkins.war --httpPort=8080
   ```
   **Windows (PowerShell):**
   ```powershell
   $env:JENKINS_HOME = "$HOME\jenkins-lab\home"
   java "-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true" -jar jenkins.war --httpPort=8080
   ```
4. Leave that terminal open (Ctrl+C stops Jenkins). The first-time password is
   printed in it, and is also in `$JENKINS_HOME/secrets/initialAdminPassword`.
5. Make sure `python3` (Windows: `python`) and `git` work in a terminal started
   by you. Jenkins uses the same `PATH`.

The Git URL for your repository in later lessons is a file URL:
`file:///home/you/learn-jenkins` (Linux), `file:///Users/you/learn-jenkins` (macOS),
`file:///C:/Users/you/learn-jenkins` (Windows). Use your real path.

## C. Native package

Follow the official page for your system, because repository keys and commands
change over time: <https://www.jenkins.io/doc/book/installing/>.

- **Linux:** add the Jenkins "stable" (LTS) repository, install Java 21, then
  `sudo apt install jenkins` (Debian/Ubuntu) or `sudo dnf install jenkins`
  (Fedora/RHEL). The service runs as the `jenkins` user. Start it with
  `sudo systemctl start jenkins`.
- **macOS:** `brew install jenkins-lts`, then `brew services start jenkins-lts`.
- **Windows:** run the official MSI installer. When it asks which account the
  service runs as, do **not** leave it as a high-privilege account if you can
  choose a normal local user.

The default port is 8080. To read a local folder with Git you must add the flag
`-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true` to Jenkins' Java options
(Linux: `sudo systemctl edit jenkins`, add under `[Service]`:
`Environment="JAVA_OPTS=-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true"`).
Or use a Git server URL instead of a folder.

## Finish: the setup wizard

Open <http://localhost:8080> in your browser.

1. **Unlock Jenkins:** paste the first-time password.
2. **Customize Jenkins:** choose **Install suggested plugins** and wait.
   (If the page says **Offline** / *This Jenkins instance appears to be offline*,
   Jenkins cannot reach the plugin site. With the Docker lab image you can safely click
   **Skip Plugin Installations**, because the plugins are already inside it.)
3. **Create First Admin User:** pick any username and a strong password, then
   **Save and Continue**. Write it in a password manager. (Do not reuse a real
   password.) You could also choose *Skip and continue as admin*, but then you keep
   signing in as `admin` with the long first-time password. Do not do that.
4. **Instance Configuration:** keep `http://localhost:8080/`, click **Save and Finish**.
5. Click **Start using Jenkins**.

If you used B or C, add the extra plugins this course needs:
**Manage Jenkins -> Plugins -> Available plugins**, search and tick
**Docker Pipeline** and **Matrix Authorization Strategy**, then **Install**.
(The Docker image already has them.)

## Expected output

- `docker version` shows a Client and a Server section (A).
- The browser shows the Jenkins dashboard with the text **Welcome to Jenkins!**,
  a **New Item** link and **Build Executor Status** (for example `0/2`).
- Bottom right of the page: **Jenkins 2.580.3** (or newer 2.x).

## Break it

1. Stop Jenkins (`docker stop jenkins`, or Ctrl+C for B). Refresh the browser.
   What do you see? Start it again and check that your admin user still works.
2. (A only) Remove the container with `docker rm -f jenkins`, run step 4 again
   with the same volume, and check that your admin user and settings are still
   there. Then ask yourself: what would happen if you had not used `-v jenkins_home:...`?

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Browser says "can't connect" | Jenkins is still starting (wait 1-2 minutes), or is stopped. `docker logs jenkins` shows progress; look for **Jenkins is fully up and running**. |
| `port is already allocated` / `Address already in use` | Another program uses 8080. Use another port: `-p 8081:8080` (Docker) or `--httpPort=8081`, then open `http://localhost:8081`. |
| `docker: Cannot connect to the Docker daemon` | Docker is not running. Start Docker Desktop or the Docker service. |
| Docker on Linux: `permission denied ... docker.sock` | Your user is not in the `docker` group. Add it with `sudo usermod -aG docker $USER`, log out and in. (Group `docker` can control the machine; use a personal machine only.) |
| `java: command not found` / `UnsupportedClassVersionError` | Java missing or too old. Install Java 21 or newer. |
| Forgot the first-time password | Read the file `secrets/initialAdminPassword` inside `JENKINS_HOME`. |
| Wizard says **Offline** or plugin installs fail | No internet, or a proxy. Click **Retry**, or **Configure Proxy**. With the Docker lab image click **Skip Plugin Installations** (the plugins are already included). |

## Quiz

1. Where does Jenkins store its settings, jobs and history?
2. Why does the course ask you not to run Jenkins as root or Administrator?
3. What does `-v jenkins_home:/var/jenkins_home` do?
4. Why must you `git commit` before Jenkins can see an edit?
5. What is the port number in the default Jenkins URL?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 02, First pipeline](../02-first-pipeline/README.md).
