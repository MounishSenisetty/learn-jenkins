# Lesson 17: Backup and restore

**Time:** 1 hour 15 minutes. **Needs:** [Lesson 08](../08-credentials/README.md) (you need a credential to test), Docker or a native Jenkins.

## Goal

Make a backup of Jenkins, restore it into a fresh Jenkins, and prove it works.

## The idea

Everything Jenkins knows lives in one folder, **`JENKINS_HOME`**. A backup is a copy
of it. A backup you have never **restored** is a hope, not a backup.

What is inside (real listing from the lab):

| Item | What it holds | Back up? |
|---|---|---|
| `config.xml` | Global settings, security settings | Yes |
| `jobs/` | Job definitions and build history | Yes |
| `nodes/` | Agent definitions | Yes |
| `credentials.xml` | Credentials, **encrypted** | Yes |
| `secrets/`, `secret.key` | The **keys that decrypt** `credentials.xml` | **Yes, essential** |
| `users/` | User accounts | Yes |
| `plugins/` | Installed plugins | Yes (or keep an exact list, see below) |
| `*.xml` files, `init.groovy.d/`, `userContent/` | Other settings | Yes |
| `workspace/` | Build working folders | No (recreated) |
| `caches/`, `logs/`, `war/` | Caches and logs | No |

> A backup contains the keys *and* the encrypted secrets together. Protect it like a
> password file: restrict access and store it encrypted.

## Steps (Docker)

Make sure Jenkins has at least one job and the `demo-token` credential from
lesson 08.

1. **Stop Jenkins** so files are not changing:
   ```bash
   docker stop jenkins
   ```
2. **Back up.** A short-lived helper container mounts the volume, makes the
   archive, and you copy it out. This works the same in bash and PowerShell and needs no
   root or special folder permissions. (Run it from the repository root.)
   ```bash
   docker run --name backup-helper -v jenkins_home:/var/jenkins_home --entrypoint tar learn-jenkins-controller czf /tmp/jenkins-backup.tgz -C /var/jenkins_home --exclude=./workspace --exclude=./caches --exclude=./logs --exclude=./war .
   docker cp backup-helper:/tmp/jenkins-backup.tgz .
   docker rm backup-helper
   ```
3. **Restore into a new, empty volume** (this simulates a new server):
   ```bash
   docker volume create jenkins_home_restored
   docker create --name restore-helper -v jenkins_home_restored:/var/jenkins_home --entrypoint tar learn-jenkins-controller xzf /tmp/jenkins-backup.tgz -C /var/jenkins_home
   docker cp jenkins-backup.tgz restore-helper:/tmp/jenkins-backup.tgz
   docker start -a restore-helper
   docker rm restore-helper
   ```
4. **Start a second Jenkins on the restored data** (port 8081, so the first can stay
   stopped or run beside it):
   ```bash
   docker run -d --name jenkins-restored --network jenkins-lab -p 8081:8080 -v jenkins_home_restored:/var/jenkins_home -v "$PWD:/repos/learn-jenkins:ro" learn-jenkins-controller
   ```
   (PowerShell: use `${PWD}`.) Open <http://localhost:8081>. **There is no setup
   wizard**: sign in with your old admin user.
5. **Test.** Your jobs are all there. Run the credentials job from lesson 08.

Start the original again any time: `docker start jenkins`.

**Native Jenkins (not tested here):** stop Jenkins, then archive `JENKINS_HOME` with the same
excludes. Linux package: `sudo systemctl stop jenkins`, then
`sudo tar czf ~/jenkins-backup.tgz -C /var/lib/jenkins --exclude=./workspace --exclude=./caches --exclude=./logs .`.
WAR: `tar czf ~/jenkins-backup.tgz -C "$JENKINS_HOME" --exclude=./workspace --exclude=./caches --exclude=./logs .`.
Windows: `Compress-Archive -Path "$env:JENKINS_HOME\*" -DestinationPath jenkins-backup.zip`
(it also copies `workspace`, which is only large, not harmful). To restore, extract
into an empty `JENKINS_HOME` of the **same or a newer** Jenkins version, owned by the
Jenkins user, then start Jenkins.

## Expected output

Backup size is about 130 MB, mostly plugins (real run). The top-level of the archive:

```text
./config.xml  ./credentials.xml  ./jobs/  ./nodes/  ./plugins/
./secret.key  ./secrets/  ./identity.key.enc  ./users/ ...
```

After restore, in the second Jenkins:

```text
22 jobs restored          (your number will differ)
```

and the credentials job prints:

```text
token length: 21
token is: ****
Finished: SUCCESS
```

## Break it

Restore a second time into **another** new volume, but leave out the keys:

```bash
docker volume create jenkins_home_nosecrets
docker create --name restore2 -v jenkins_home_nosecrets:/var/jenkins_home --entrypoint tar learn-jenkins-controller xzf /tmp/jenkins-backup.tgz -C /var/jenkins_home --exclude=./secrets --exclude=./secret.key
docker cp jenkins-backup.tgz restore2:/tmp/jenkins-backup.tgz
docker start -a restore2 && docker rm restore2
```
Start Jenkins on it (port 8082) and run the credentials job. Does it fail? Look at
`token length`.

Clean up: `docker rm -f jenkins-restored` and `docker volume rm jenkins_home_restored jenkins_home_nosecrets`.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Permission denied` writing the archive to a folder you mounted | The Jenkins user inside the container (uid 1000) cannot write to your folder. Use `docker cp` as above instead of a bind mount. |
| Restored Jenkins asks for the setup wizard | The restore went into the wrong place or `JENKINS_HOME` is not the restored volume. Check the `-v` argument. |
| Jobs are there but plugins are missing/old | `plugins/` was not backed up. Keep a list (`jenkins-plugin-cli --list`, or Manage Jenkins -> Plugins -> Installed) and reinstall the same versions. |
| Credentials exist but values are garbage | **`secrets/` was not restored** (see Break it). Always restore `secrets/` and `secret.key` with `credentials.xml`. |
| Files owned by root after a restore | Fix ownership: the Jenkins user must own `JENKINS_HOME` (`chown -R jenkins: ...`, or restore as the Jenkins user as above). |
| Backup taken while running looks corrupt | Files were changing. Stop Jenkins first, or use a filesystem snapshot. |
| Backup only on the same disk | A dead disk takes both. Copy backups to another machine or storage. |

## Quiz

1. Where does Jenkins keep its data?
2. Why must `secrets/` be backed up together with `credentials.xml`?
3. Which folders can you safely leave out, and why?
4. How do you know a backup works?
5. Why should a backup be stored securely?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 18, Upgrades](../18-upgrades/README.md).
