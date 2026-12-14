# Lesson 08: Credentials

**Time:** 1 hour 15 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Store a secret in Jenkins, use it in a pipeline without printing it, and log in
to a private Git repository.

## The idea

A **credential** is a secret Jenkins stores for you (encrypted) and gives to a
build only when asked. Never write a password, token or key in a Jenkinsfile or
in Git: the repository is public to anyone who can read it, and its history keeps
it forever.

Common credential **kinds**:

| Kind | Use |
|---|---|
| **Secret text** | One value, such as an API token |
| **Username with password** | A login (for Git over HTTPS, use a *personal access token* as the password) |
| **SSH username with private key** | Git over SSH |
| **Secret file** | A whole file, such as a config |

Every credential has an **ID** (the name your Jenkinsfile uses) and a
**scope** (Global = any job; System = only Jenkins itself).

In a pipeline you use **`withCredentials`**: inside its braces the secret is in an
environment variable; Jenkins **masks** it (replaces it by `****`) if it appears in
the log. Masking has limits: it only hides the *exact* text. Transform the secret
(reverse it, split it, base64-encode it) and it appears in clear.

**Use single quotes** around shell text that mentions the variable
(`sh 'echo $TOKEN'`). With double quotes, Groovy puts the secret into the script
text before the shell runs, and Jenkins warns you.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): reads a secret text credential `demo-token`.
- [`Jenkinsfile.leak`](Jenkinsfile.leak): shows masking is not magic.
- [`Jenkinsfile.git-login`](Jenkinsfile.git-login): clones a private repo with credential `git-login`.
- [`git_server.py`](git_server.py): a tiny Git server that can require a login, so
  you can practise a private repository without any website.

## Steps

### 1. Secret text

1. **Manage Jenkins -> Credentials -> System -> Global -> Add Credentials**.
2. Choose the type **Secret text**, click **Next**. **Secret:** any made-up text,
   e.g. `demo-secret-value-123` (never a real token in a lab). **ID:** `demo-token`.
   Click **Create**.
3. New job `creds-demo` (**Pipeline script from SCM**, branch `*/lab`,
   Script Path `course/08-credentials/Jenkinsfile`). **Build Now**.

### A pretend private Git server

For the private-repository practice (this also reproduces [lesson 04](../04-jenkinsfile-from-git/README.md)'s error).
Choose your own made-up user and password.

**Docker:** (Jenkins and the server must be on the same machine, so run it *inside* the Jenkins container)

```bash
docker exec -d -e GIT_USER=demo -e GIT_PASS=pick-a-made-up-password jenkins \
  python3 /repos/learn-jenkins/course/08-credentials/git_server.py /repos
```

**WAR / native** (the folder is the one that **contains** your `learn-jenkins` clone):

```bash
GIT_USER=demo GIT_PASS=pick-a-made-up-password python3 course/08-credentials/git_server.py ..
```
```powershell
$env:GIT_USER = "demo"; $env:GIT_PASS = "pick-a-made-up-password"
python course/08-credentials/git_server.py ..
```

Test it: `git clone http://localhost:8000/learn-jenkins` must fail with
`could not read Username`, and `git clone http://demo:<password>@localhost:8000/learn-jenkins x`
must work. (Docker: run these with `docker exec jenkins ...`.)

### 2. Git login

1. Add a credential (same path; type **Username with password**): Username `demo`,
   Password = the one you chose, **ID** `git-login`.
2. Make job `private-git` (**Pipeline script from SCM**) with URL
   `http://localhost:8000/learn-jenkins`, branch `*/lab`, **Credentials**
   `demo/****** (git-login)` and Script Path
   `course/04-jenkinsfile-from-git/Jenkinsfile`. Without the credential the build
   fails; with it, it passes.
3. Make another job with Script Path `course/08-credentials/Jenkinsfile.git-login`
   (this job can still read `file:///repos/learn-jenkins` without a credential). It clones the repo again *inside* the
   pipeline with `git url: ..., credentialsId: 'git-login'`.

## Expected output

`creds-demo` log:

```text
Masking supported pattern matches of $API_TOKEN
+ python3 -c import os; print('token length:', len(os.environ['API_TOKEN']))
token length: 21
+ echo token is: ****
token is: ****
Finished: SUCCESS
```

The pipeline *has* the real value (length 21) but the log shows `****`.

`private-git` log (with the credential):

```text
using credential git-login
using GIT_ASKPASS to set credentials git login
...
Branch: origin/lab
```

## Break it

1. **Leak a secret.** Make a job with Script Path
   `course/08-credentials/Jenkinsfile.leak`. Build it. What does the log show?
   What does this teach you about masking?
2. **Wrong ID.** In `Jenkinsfile` change `demo-token` to `demo-tokn`, commit, build.
3. **Double quotes.** Change a `sh '...$API_TOKEN...'` into
   `sh "echo using ${API_TOKEN}"`. What warning appears?

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `ERROR: Could not find credentials entry with ID 'demo-tokn'` | The ID in the Jenkinsfile does not match any credential. IDs are case-sensitive; check **Manage Jenkins -> Credentials**. Also check the credential's scope/folder is visible to the job. |
| `fatal: could not read Username ... terminal prompts disabled` | Private repo and no credential selected in the job's SCM section. |
| `Authentication failed` / HTTP 401 / 403 | Wrong password, or a GitHub password where a **personal access token** is required. Tokens expire: create a new one. |
| `Host key verification failed` (SSH) | The agent does not know the Git server. Add its key to `known_hosts` for the Jenkins user. |
| Secret shows in the log | It was transformed or written in a file you then printed. Never print secrets; don't `set -x` around them; rotate (replace) any secret that leaked. |
| After restoring a backup, credentials are garbage | You restored without `secrets/` ([lesson 17](../17-backup-and-restore/README.md)). |

## Quiz

1. Why must secrets never be written in a Jenkinsfile?
2. What does Jenkins print instead of a masked secret?
3. Give one way masking can fail.
4. Why prefer single quotes in `sh '... $TOKEN ...'`?
5. A job says `Could not find credentials entry with ID 'x'`. What do you check?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 09, Parameters](../09-parameters/README.md).
