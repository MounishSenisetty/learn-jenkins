# Lesson 15: Answers

1. A step named `hello`: write `hello()` in a Jenkinsfile and it prints `hi`.
2. It loads the shared library `x` for this Jenkinsfile. `_` is a dummy statement
   Groovy needs after an annotation.
3. It says which sub-folder of the repository is the library root (the folder that
   holds `vars/`), so a library can live inside a larger repository.
4. So a change to the library cannot suddenly break (or alter) every pipeline;
   you upgrade each user on purpose.
5. A trusted library runs outside the sandbox with full Jenkins power. Whoever can
   change it can run anything on the controller.

## Break it

1. `ERROR: Could not find any definition of libraries [course-libb]` followed by
   `WorkflowScript: Loading libraries failed` (real message). Fix the name.
2. Yes: because the library follows `lab` (**Default version**), the new behavior shows
   on the next build with no Jenkinsfile change. With `@Library('course-lib@<old-commit>')`
   the build uses the old library code again. Remember to allow "version override" if
   needed in the library settings.
