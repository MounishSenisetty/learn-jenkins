# Lesson 04: Answers

1. It is versioned, reviewable, and travels with the code; you can see who
   changed the pipeline and roll it back.
2. The path of the Jenkinsfile inside the repository, for example
   `course/04-jenkinsfile-from-git/Jenkinsfile`.
3. Wrong URL: `fatal: ... does not appear to be a git repository` (or
   `Repository not found` / `Could not resolve host`). Private repo:
   `fatal: could not read Username ... terminal prompts disabled`.
4. Each node that runs the build clones the repo itself. An address that only
   works on the controller (such as a local folder or `localhost`) fails elsewhere.
5. The change is not **committed**; or it is committed on a different branch than
   the one the job builds; or the Script Path points at another file.

## Break it

1. `ERROR: Error cloning remote repo 'origin'` ... `fatal: '/repos/learn-jenkin'
   does not appear to be a git repository`. Fix the typo in the URL.
2. `ERROR: Couldn't find any revision to build. Verify the repository and branch
   configuration for this job.` Fix: use a branch that exists (`*/lab`).
3. `fatal: could not read Username for 'http://localhost:8000': terminal prompts
   disabled`. Fix: create a credential and select it in the job. With the
   credential selected the log says `using credential git-login` and the build
   succeeds.
