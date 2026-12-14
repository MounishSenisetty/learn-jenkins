# Lesson 09: Answers

1. `params.OPERATION` (in a string: `"${params.OPERATION}"`).
2. A user can type shell syntax (`;`, `&&`, `$(...)`) that the shell runs as extra
   commands: **command injection**.
3. Any two of `string`, `choice`, `booleanParam`, `password`, `text`, `file`.
4. Jenkins learns the parameter list by running the Jenkinsfile; the first run
   registers them.
5. It rejects any A or B that is not a plain number (`^-?\d+(\.\d+)?$`) before
   anything reaches the shell.

## Break it

1. `ERROR: Not a number: 2;rm`, result `FAILURE`; stage **Calculate** is skipped.
2. With no validation, the shell runs both commands. Real run:
   ```text
   + python3 calc.py add 1 1 ; echo INJECTED #
   2.0
   + echo INJECTED
   INJECTED
   ```
   An attacker could run any command as the Jenkins user. Validate first.
