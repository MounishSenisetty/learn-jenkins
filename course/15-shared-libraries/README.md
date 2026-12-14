# Lesson 15: Shared libraries

**Time:** 1 hour 30 minutes. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Move repeated pipeline code into a **shared library** that many Jenkinsfiles can use.

## The idea

When ten projects all copy the same `py(...)` helper or the same
build-test-package pipeline, a fix has to be made ten times. A **shared library** is
a Git repository (or a folder in one) of Groovy code that Jenkins loads on request.

Folder layout (`library/` in this lesson):

```text
library/
  vars/            # "global variables": each file becomes a step you can call
    py.groovy             -> use as:  py '-m unittest'
    calcPipeline.groovy   -> use as:  calcPipeline(appDir: 'course/app')
  src/             # (optional) ordinary Groovy classes
  resources/       # (optional) data files
```

The `call` method inside a `vars/NAME.groovy` file runs when you write `NAME(...)`.

In the Jenkinsfile, `@Library('course-lib') _` loads the library named `course-lib`
(the underscore `_` is a placeholder Groovy needs after an annotation).
You can pin a version: `@Library('course-lib@v1.2')` (a branch, tag or commit).

**Trust.** Libraries set up in *Manage Jenkins -> System* are **trusted**: their code
runs **outside the sandbox**, so only administrators should change them.
A library from a *folder* is untrusted and runs in the sandbox.

## Files in this folder

- [`library/vars/py.groovy`](library/vars/py.groovy): run Python on any OS.
- [`library/vars/calcPipeline.groovy`](library/vars/calcPipeline.groovy): a whole pipeline as one step.
- [`Jenkinsfile`](Jenkinsfile): calls `calcPipeline(...)`.
- [`Jenkinsfile.steps`](Jenkinsfile.steps): a normal pipeline using only the `py` step.

## Steps

1. **Manage Jenkins -> System**. Find **Global Trusted Pipeline Libraries** -> **Add**.
   - **Name:** `course-lib`
   - **Default version:** `lab`
   - **Retrieval method:** *Modern SCM*, **Source Code Management:** *Git*,
     **Project Repository:** `file:///repos/learn-jenkins` (or your path)
   - **Library Path (optional):** `course/15-shared-libraries/library`
     (it is further down, after **Behaviours**; it tells Jenkins the library is in a
     sub-folder, not at the repository root)
   - **Save**.
2. Create job `library-demo` (**Pipeline script from SCM**, `*/lab`, Script Path
   `course/15-shared-libraries/Jenkinsfile`). **Build Now**.
3. Create `library-steps-demo` with Script Path
   `course/15-shared-libraries/Jenkinsfile.steps` and build it.

## Expected output

```text
Loading library course-lib@lab:course/15-shared-libraries/library/
Attempting to resolve lab from remote references...
Found match: refs/heads/lab revision b2a4c98380cec06274bc789133c1e9ab52fe7638
...
+ python3 -m unittest -v
test_add (test_calc.TestCalc.test_add) ... ok
...
OK
Finished: SUCCESS
```

## Break it

1. In `Jenkinsfile` change `@Library('course-lib') _` to `@Library('course-libb') _`.
   What error do you get?
2. Edit `library/vars/py.groovy` (for example make it `echo` the command first),
   **commit**, and rebuild `library-steps-demo` without touching its Jenkinsfile. Does
   the new behavior appear? Now pin the Jenkinsfile with `@Library('course-lib@<old-commit>')` and rebuild.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `ERROR: Could not find any definition of libraries [course-lib]` | The name is misspelled, or the library is not defined in *Manage Jenkins -> System*. |
| `No such DSL method 'py'` / `No such property: calcPipeline` | The file is not under `vars/`, its name does not match, or the library path is wrong (**Library Path** must be the folder that contains `vars/`). |
| `WorkflowScript: Loading libraries failed` | Read the line above it; usually a wrong version (`@Library('x@nope')`) or a Git/URL problem. |
| Your edit is not used | It is not committed, or the library's **Default version** points to another branch, or the library is cached. Commit, and use the right branch. |
| `Scripts not permitted to use ...` | The library is untrusted (defined in a folder) so the sandbox applies. Use only allowed steps or have an admin approve ([lesson 16](../16-security/README.md)). |
| The pipeline in `vars/` fails with `pipeline` already defined | Use only one `pipeline { }` per run; a library step that defines it must be the only thing in the Jenkinsfile. |

## Quiz

1. What does a file `vars/hello.groovy` with `def call() { echo 'hi' }` give you?
2. What is `@Library('x') _`?
3. What does **Library Path** do?
4. Why pin a library version?
5. Why are system-wide libraries a security-sensitive thing?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 16, Security](../16-security/README.md).
