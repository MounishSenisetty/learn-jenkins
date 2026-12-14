# Lesson 18: Upgrades

**Time:** 1 hour 15 minutes. **Needs:** [Lesson 17](../17-backup-and-restore/README.md).

## Goal

Upgrade Jenkins safely from one LTS line to the next, check it worked, and roll back
if it did not.

## The idea

Jenkins has two release lines:

- **Weekly**: a new version about every week. Fast, but changes often.
- **LTS (Long-Term Support)**: one version chosen every 12 weeks as a baseline
  (such as **2.580**), then bug-fix releases (2.580.1, .2, .3). **Use LTS for anything
  you depend on.**

Upgrade rules:

1. **Read first**: the official upgrade guide and changelog,
   <https://www.jenkins.io/doc/upgrade-guide/>. Note the required **Java** version
   (this course: Java 21 or newer) and any breaking changes.
2. **Back up first** (lesson 17). Always.
3. **Try it on a copy** of your data before touching the real server.
4. Upgrade **one step at a time** (one LTS line), then check, then update plugins.
5. Know how to **roll back**: restore the backup. Going backwards by just starting an
   older version on upgraded data is not supported.

## Steps (Docker)

You will upgrade from LTS **2.568.3** to **2.580.3**. (If the old tag disappears from
Docker Hub, pick any older LTS tag listed there.)

1. Build the old and the new lab image (run from the repository root):
   ```bash
   docker build --build-arg JENKINS_TAG=2.568.3-lts-jdk21 -f course/01-setup/docker/Dockerfile.controller -t learn-jenkins-controller:old course/01-setup/docker
   docker build -f course/01-setup/docker/Dockerfile.controller -t learn-jenkins-controller:new course/01-setup/docker
   ```
2. Start the **old** version on its own volume, with a first-time setup (open
   <http://localhost:8083>; see lesson 01 for the wizard):
   ```bash
   docker run -d --name upgrade-demo --network jenkins-lab -p 8083:8080 -v upgrade_home:/var/jenkins_home learn-jenkins-controller:old
   docker exec upgrade-demo cat /var/jenkins_home/secrets/initialAdminPassword
   ```
   Finish the wizard, then create a small job (for example the pipeline from lesson 02)
   and run it once. At the bottom right the page says **Jenkins 2.568.3**.
3. **Back up** (stop first), exactly as in lesson 17 but with this volume and image:
   ```bash
   docker stop upgrade-demo
   docker run --name backup-helper -v upgrade_home:/var/jenkins_home --entrypoint tar learn-jenkins-controller:old czf /tmp/pre-upgrade.tgz -C /var/jenkins_home --exclude=./workspace --exclude=./caches --exclude=./logs --exclude=./war .
   docker cp backup-helper:/tmp/pre-upgrade.tgz .
   docker rm backup-helper
   ```
4. **Upgrade**: run the *new* image on the *same volume*:
   ```bash
   docker rm upgrade-demo
   docker run -d --name upgrade-demo --network jenkins-lab -p 8083:8080 -v upgrade_home:/var/jenkins_home learn-jenkins-controller:new
   docker logs upgrade-demo 2>&1 | grep -i upgraded
   ```
5. **Check**: sign in; the footer says **Jenkins 2.580.3**; your job is there; run it again.
   Then **Manage Jenkins -> Plugins -> Updates**: install plugin updates and restart.
   Also read **Manage Jenkins** for warnings (old data, deprecated settings).

**Native installs:** Linux packages: `sudo apt update && sudo apt install jenkins` (or the
`dnf` equivalent) upgrades within the repository you configured (LTS repository for LTS).
WAR: stop Jenkins, replace `jenkins.war` with the new LTS WAR, check its SHA-256 as in
lesson 01, start it. macOS: `brew upgrade jenkins-lts`. Windows MSI: run the newer
installer. (These were not run in the course test.)

## Expected output

```text
INFO hudson.PluginManager#loadDetachedPlugins: Upgraded Jenkins from version 2.568.3 to version 2.580.3. ...
```

The job is still present, its old build #1 is still there, and a new run is **#2**.
(Real run. The lab sandbox also logged a harmless update-site network error; yours may not.)

## Break it

1. **Wrong rollback.** Stop the upgraded Jenkins and start the **old** image on the
   **same (upgraded) volume**:
   ```bash
   docker rm -f upgrade-demo
   docker run -d --name upgrade-demo --network jenkins-lab -p 8083:8080 -v upgrade_home:/var/jenkins_home learn-jenkins-controller:old
   docker logs upgrade-demo 2>&1 | grep SEVERE
   ```
   Look for errors, and run the job (which build number does it get?).
2. **Right rollback.** Restore the pre-upgrade backup into a **new** volume and start the
   old image on it:
   ```bash
   docker rm -f upgrade-demo
   docker volume create upgrade_rollback
   docker create --name restore-helper -v upgrade_rollback:/var/jenkins_home --entrypoint tar learn-jenkins-controller:old xzf /tmp/pre-upgrade.tgz -C /var/jenkins_home
   docker cp pre-upgrade.tgz restore-helper:/tmp/pre-upgrade.tgz
   docker start -a restore-helper && docker rm restore-helper
   docker run -d --name upgrade-demo --network jenkins-lab -p 8083:8080 -v upgrade_rollback:/var/jenkins_home learn-jenkins-controller:old
   ```
   Which build number does the job get now? Why?

Clean up: `docker rm -f upgrade-demo`, then `docker volume rm upgrade_home upgrade_rollback`.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Jenkins will not start after upgrade; log mentions a Java version (`UnsupportedClassVersionError`) | The new Jenkins needs a newer Java. Install Java 21 or newer (the Docker image has it). |
| `SEVERE ... Failed Loading plugin X` | A plugin needs a different Jenkins or a missing dependency. In the lab this happened when the *old* Jenkins was started on upgraded data. Update/replace that plugin, or roll back from the backup. |
| After upgrade a plugin shows as "needs update" or "broken" | Manage Jenkins -> Plugins -> Updates; install all updates, restart. Check the plugin's page for a breaking change. |
| Builds fail that passed before | Read the changelog; a plugin update or Java change may have changed behavior. Compare the console log with a good old build. If it is not quickly fixable, roll back. |
| `Manage Jenkins` shows *"Plugins Failed to start"* or *"Data from old version"* | Use the offered **Manage** / **Discard unreadable data** links only after you have a backup. |
| You upgraded straight over many versions | Do one LTS line at a time and read each upgrade guide. |

## Quiz

1. What is the difference between the weekly and LTS release lines?
2. List the first three things to do before upgrading.
3. Why is "start the old version on the new data" not a rollback?
4. Which Java version does Jenkins 2.580.x need?
5. How do you prove an upgrade worked?

Answers: [ANSWERS.md](ANSWERS.md). Next: the [Final project](../final-project/README.md).
