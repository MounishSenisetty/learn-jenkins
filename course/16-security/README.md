# Lesson 16: Security

**Time:** 2 hours. **Needs:** [Lessons 08](../08-credentials/README.md), [11](../11-agents/README.md), [15](../15-shared-libraries/README.md).

## Goal

Lock down a Jenkins instance: sign-in, permissions, safe scripts, safe builds, and a
checklist you can reuse.

## The idea

Jenkins can run any command on its machines, so **whoever controls Jenkins controls
those machines and every secret they can reach**. Security is layers:

| Layer | What it does |
|---|---|
| **Authentication** (*security realm*) | Who are you? Jenkins' own user database, or LDAP/SSO. |
| **Authorization** | What may you do? **Matrix-based security** is a grid of users x permissions (Overall/Read, Job/Build, Job/Configure ...). |
| **CSRF protection** (*crumb*) | Stops a malicious web page from making your browser trigger Jenkins actions. Scripts must send a *crumb* or use an **API token**. |
| **API tokens** | A per-user secret for scripts; you can revoke it without changing your password. |
| **Script Security** | The **sandbox** runs pipeline code in a restricted mode. Anything not on the safe list needs an administrator to approve its *signature*. |
| **Agents** | Run builds on agents, **not** on the controller: set the controller to **0 executors**. |
| **Credentials** | Stored encrypted; use scoping and masking; rotate leaked ones. |
| **Updates** | Install security updates for core and plugins promptly. |
| **Network** | Put Jenkins behind HTTPS (a reverse proxy); don't expose it directly to the internet. |

## Steps

Use a throwaway Jenkins (your lab). All users here are examples; invent your own
passwords and never reuse a real one.

### 1. A second user

1. **Manage Jenkins -> Security** (the Security page): make sure the **Security
   Realm** is *Jenkins' own user database* and **Allow users to sign up** is **off**.
2. **Manage Jenkins -> Users -> Create User**: username `dev`, any password.

### 2. Matrix permissions

1. Install the **Matrix Authorization Strategy** plugin if missing (the lab image has it).
2. **Manage Jenkins -> Security -> Authorization -> Matrix-based security.**
3. Add your admin user: tick **Administer**.
4. Add `dev`: tick only **Overall/Read**, **Job/Read** and **Job/Build**.
5. Do **not** grant anything to *Anonymous*. **Save**.
6. Sign in as `dev` in a private browser window. You can open jobs and click
   **Build Now**, but there is no **New Item**, and **Manage Jenkins** does not work.

(Be careful: your admin user needs **Administer** *before* you save, or you lock
yourself out. See Troubleshooting.)

### 3. Controller executors

**Manage Jenkins -> Nodes -> Built-In Node -> Configure -> Number of executors: 0.**
From now on, builds can only run on agents ([lesson 11](../11-agents/README.md)).

### 4. Script Security

1. Create a job `sandbox-demo` with this inline script:
   ```groovy
   pipeline {
       agent any
       stages { stage('Peek') { steps { script {
           echo "Jenkins home: ${jenkins.model.Jenkins.get().getRootDir()}"
       } } } }
   }
   ```
2. Build it. It fails. Open the script approval page, `http://localhost:8080/manage/scriptApproval/`
   (it is titled *ScriptApproval*; older Jenkins versions call it *In-process Script Approval*):
   there is a pending signature `staticMethod jenkins.model.Jenkins get`. **Read it, understand
   it**, and click **Deny**.

### 5. API token and CSRF (command line)

A script that logs in with a password and POSTs without a crumb is refused; an API
token works. (PowerShell: use `curl.exe` with the same arguments.)

```bash
# 1. password only, no crumb -> refused
curl -i -X POST -u dev:<password> http://localhost:8080/job/hello-pipeline/build
# 2. user menu -> Security -> API Token -> Add new Token (copy it once), then:
curl -i -X POST -u dev:<api-token> http://localhost:8080/job/hello-pipeline/build
```

## Expected output

(From a real run on Jenkins 2.580.3.)

- Anonymous request to `/api/json`: HTTP `403`.
- POST with a password and no crumb:
  `HTTP ERROR 403 No valid crumb was included in the request`.
- POST with a valid API token: `201`.
- As `dev` (with a valid session crumb): open a job `200`, build `201`, create a job
  `403`, open `/script` (the Script Console) `403`.
- The `sandbox-demo` build fails with:
  ```text
  Scripts not permitted to use staticMethod jenkins.model.Jenkins get. Administrators can decide whether to approve or reject this signature.
  ```
- With 0 controller executors and no agent online, a build's log stops at
  `[Pipeline] node` and never continues.

## Break it

1. As `dev`, try to create a job and to open `/script`. What do you get, and why is
   that the right answer?
2. Approve the signature in step 4 and rebuild. What did approval allow? Then remove it
   (script approval page -> **Clear Approvals**).
3. Set the controller's executors to 0, take your agent offline, and start a build.
   What does it do? Bring the agent back.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Locked out after changing authorization | Your user lost **Administer**. On a lab machine: stop Jenkins, set `<useSecurity>false</useSecurity>` in `config.xml` inside `JENKINS_HOME`, start Jenkins, fix the permissions, re-enable. Or restore a backup ([lesson 17](../17-backup-and-restore/README.md)). |
| `No valid crumb was included in the request` (403) | A script used a password without a crumb. Use an **API token** (needs no crumb), or fetch `/crumbIssuer/api/json` and send the crumb header together with the same session cookie. |
| `Scripts not permitted to use ...` | The Script Security sandbox blocked it. Prefer a pipeline *step*; if there is a real need, review the signature before approving. |
| A plugin warns it has security vulnerabilities | Update it in **Manage Jenkins -> Plugins -> Updates**; remove plugins you do not use. |
| Everyone can do everything | Authorization is "Logged-in users can do anything", or Anonymous has rights. Switch to matrix-based security and remove the Anonymous row. |
| Secrets in build logs | See [lesson 08](../08-credentials/README.md); rotate leaked secrets. |

## The checklist

- [ ] Sign-up disabled; real users only; strong passwords or SSO
- [ ] Matrix (or role-based) authorization; nothing for Anonymous
- [ ] CSRF protection **on** (it is by default)
- [ ] Controller has **0 executors**; builds run on agents
- [ ] Agents and builds run as **non-root** users
- [ ] Sandbox on; script approvals reviewed; few trusted libraries
- [ ] Credentials scoped; never printed; rotated when leaked
- [ ] Plugins and core on supported versions; security updates applied
- [ ] HTTPS in front; Jenkins not exposed directly to the internet
- [ ] Backups include `secrets/`, and you have tested a restore

## Quiz

1. Authentication vs authorization: what is the difference?
2. Why set the controller to 0 executors?
3. What is a crumb, and what is an easier alternative for scripts?
4. What does Script Security's sandbox protect against?
5. You are locked out after a permission change. Name one recovery path.

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 17, Backup and restore](../17-backup-and-restore/README.md).
