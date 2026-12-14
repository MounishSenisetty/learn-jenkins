# What was and was not verified

Every lesson was run on a real Jenkins **2.580.3 LTS** (Java 21), using the Docker lab image from lesson 01, on Linux.
The results below are real runs. Nothing is claimed that was not run.

## Verified by running it

| Lesson | What was run and seen |
|---|---|
| 01 Setup | Lab image builds; plugins load; controller runs as a non-root user; setup wizard and `initialAdminPassword` work; WAR route (`java -jar jenkins.war`, checksum matched) |
| 02–03 | First pipeline and stages; a failing stage fails the build |
| 04 | Jenkinsfile from Git. Wrong URL, wrong branch and private repo (`terminal prompts disabled`) reproduced; the credential fix works |
| 05 | Green build, failing test, and a script that is never run (build stays green) |
| 06 | No build before the first manual run; an SCM change then triggered a build within about a minute; polling log captured |
| 07 | Artifacts and JUnit report (5/5); failing test shows 4 pass / 1 fail; renamed test file gives "no tests were found" |
| 08 | Credential masking (`****`); the reverse-string leak; wrong ID error; Git login credential |
| 09 | Parameter defaults; regex validation; the injection example really runs |
| 10 | Parallel stages (about 6.5 s); `failFast` stops early |
| 11 | Inbound agent over WebSocket as a non-root user; missing label stays waiting; executor deadlock |
| 12 | Docker build/run; Docker agent; the three Docker errors (`not found`, `permission denied`, daemon not reachable) |
| 13 | Approval, abort, input timeout, `disableConcurrentBuilds` |
| 14 | Multibranch: `main`, `feature-x`, `feature-y`; wrong Script Path shows no jobs |
| 15 | Global shared library, `vars/` steps, "could not find any definition of libraries" error |
| 16 | Anonymous 403; missing-crumb 403; API token works; matrix authorization; Script Security sandbox error |
| 17 | Backup, restore to a fresh volume, credential job passes; restore without `secrets/` fails to decrypt |
| 18 | In-place upgrade 2.568.3 to 2.580.3; wrong rollback shows plugin load errors; restore-from-backup rollback works |
| Final project | Broken pipeline: all four bugs hit; solution pipeline passes on a multibranch job |

Also done: the Jenkins screens were checked in a real browser (Playwright), and several lessons were re-run from a
clean clone, from the lesson README commands only (03, 05, 07, 08, 09, 10, 11).

## NOT verified

- macOS and Windows: installers, Homebrew, and the Windows `bat`/PowerShell command variants.
- Linux `apt`/`dnf` native packages.
- Docker Desktop (macOS/Windows) socket permissions for lesson 12.
- Backup and upgrade commands for a **native** (non-Docker) install. Only the Docker versions ran.
- A hosted Git service (private repo, webhooks). A local Git server stood in for it.
- The plugin update flow and the "Install suggested plugins" wizard path. The test machine could not reach the
  Jenkins update site, so the wizard showed "Offline". Both are written from the docs.
- Starting an agent from `agent.jar` on a separate real machine (only the Docker agent ran).
- Email and chat notifications.
- The `config.xml` lockout-recovery tip in lesson 16.

## Test-environment notes

- The lab image was built through a TLS-intercepting proxy, so the test used a copy of the base image with the proxy
  certificate added. The course `Dockerfile` itself was not changed and builds unmodified on a normal network.
- Local `file://` Git URLs need `-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true`. The lab image sets it.
  Do not set it on a real server.
