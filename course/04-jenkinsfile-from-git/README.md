# Lesson 04: Jenkinsfile from Git

**Time:** 1 hour. **Needs:** [Lesson 03](../03-stages/README.md); your repository
copy from [lesson 01](../01-setup/README.md) (branch `lab`).

## Goal

Keep the pipeline in a file in Git (a **Jenkinsfile**) instead of pasting it into
Jenkins, and learn the two most common checkout errors: a wrong URL and a
private repository.

## The idea

**Pipeline as code**: the Jenkinsfile lives next to the source code, so it is
reviewed, versioned and rolled back like any other file. A job of type
**Pipeline script from SCM** (SCM = source control management, here Git) does:

1. clone the repository **on a node** to read the Jenkinsfile (the job's `@script` folder),
2. run that Jenkinsfile; its steps then use the **workspace**.

Settings you give the job: the repository **URL**, a **branch**, a **Script
Path** (where the Jenkinsfile is inside the repo), and optionally a
**credential** (lesson 08) if the repo is private.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): prints the branch, the commit and the files it got.

## Steps

1. In your clone, on branch `lab`, check the file exists and is committed:
   ```bash
   git status
   git log --oneline -1
   ```
2. In Jenkins: **New Item** -> `from-git` -> **Pipeline** -> **OK**.
3. In **Pipeline**, set **Definition** to **Pipeline script from SCM**.
4. **SCM:** `Git`. **Repository URL:**
   - Docker: `file:///repos/learn-jenkins`
   - WAR/native: `file:///your/path/to/learn-jenkins` (see [lesson 01](../01-setup/README.md))
5. **Branches to build -> Branch Specifier:** change the default `*/master` to `*/lab`.
   (Forgetting this is the "wrong branch" error below.)
6. **Script Path:** `course/04-jenkinsfile-from-git/Jenkinsfile`.
7. **Save**, then **Build Now**, then open **Console Output**.

## Expected output

(Trimmed. Jenkins prints many `git` lines; the important ones are shown.)

```text
Started by user <you>
Checking out git file:///repos/learn-jenkins into /var/jenkins_home/workspace/from-git@script/... to read course/04-jenkinsfile-from-git/Jenkinsfile
Fetching upstream changes from file:///repos/learn-jenkins
Checking out Revision 360919086d8e... (refs/remotes/origin/lab)
Running on Jenkins in /var/jenkins_home/workspace/from-git
Branch: origin/lab
Commit: 360919086d8ec4ce99a72c6fbcb2e88a578af23b
+ git log -1 --oneline
3609190 init
+ ls course/app
Dockerfile
calc.py
package.py
run_tests.py
test_calc.py
Finished: SUCCESS
```

The commit hash and message are yours. The same hash appears in `git log`.

## Break it

Do all three, one at a time, and read the log each time.

1. **Wrong URL.** Edit the job (Configure) and change `learn-jenkins` in the URL to
   `learn-jenkin`.
2. **Wrong branch.** Restore the URL and change **Branches to build** to `*/master`.
3. **Private repository.** This needs a Git server that asks for a login. Start the
   pretend private server from [lesson 08](../08-credentials/README.md#a-pretend-private-git-server)
   (or use a real private repository) and use its URL `http://localhost:8000/learn-jenkins`
   with no credential.

## Troubleshooting

| Symptom (in the log) | Cause and fix |
|---|---|
| `Checkout of Git remote ... aborted because it references a local directory ... ALLOW_LOCAL_CHECKOUT` | Jenkins blocks `file://` URLs by default. Start Jenkins with `-Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true` ([lesson 01](../01-setup/README.md)), or use a Git server URL. |
| `fatal: '/repos/learn-jenkin' does not appear to be a git repository` | **Wrong URL** (typo, wrong path, wrong owner/name). Open the URL in a browser or run `git ls-remote <url>` in a terminal. |
| `fatal: could not read Username for 'http://localhost:8000': terminal prompts disabled` | **Private repository (or login needed).** Jenkins cannot type a password. Add a *Username with password* credential and select it in the job ([lesson 08](../08-credentials/README.md)). For GitHub use a *personal access token* as the password. |
| `ERROR: Couldn't find any revision to build. Verify the repository and branch configuration` | **Wrong branch name.** Check `git branch -a`. Branches are written `*/name`. |
| `fatal: detected dubious ownership in repository` | The folder belongs to another operating-system user. Lab fix: `git config --system --add safe.directory '*'` on that node (already done in the lab images). |
| `ERROR: Error fetching remote repo 'origin'` on an agent | The **agent** clones the repo itself, so the URL must work *from the agent* ([lesson 11](../11-agents/README.md)). |
| `Jenkinsfile not found` / `Unable to find ... Jenkinsfile` | Script Path is wrong or the file is not committed. Run `git ls-files course/04-jenkinsfile-from-git`. |
| Build runs an old Jenkinsfile | You forgot to `git commit` (or you committed on another branch). |

## Quiz

1. What is the benefit of a Jenkinsfile in Git over a pasted script?
2. What does "Script Path" mean?
3. Which error message means "the URL is wrong"? Which means "the repo is private"?
4. Why must the repo URL work from an agent as well as from the controller?
5. You edit the Jenkinsfile and click Build Now, but the old version runs. Name two likely causes.

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 05, Build and test](../05-build-and-test/README.md).
