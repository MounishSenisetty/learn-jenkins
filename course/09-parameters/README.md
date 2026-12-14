# Lesson 09: Parameters

**Time:** 1 hour. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Let a person choose values when starting a build, and handle that input safely.

## The idea

A **parameter** is an input to a build. Types: `string`, `choice` (a drop-down),
`booleanParam` (a tick box), `password`, and more. Inside the pipeline you read
them with `params.NAME`.

Anything a user types is **untrusted input**. If you paste it into a shell command,
a value like `1 ; rm -rf ...` becomes **command injection**: the shell runs the
extra command. Always validate input (allow only what you expect) *before* it
reaches a shell.

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): choice + two strings + a tick box, with a validation stage.

## Steps

1. New job `params-demo` (**Pipeline script from SCM**, branch `*/lab`, Script Path
   `course/09-parameters/Jenkinsfile`). **Save**.
2. **Build Now** (first build uses the default values, `add 2 3`).
3. Now the left menu shows **Build with Parameters**. Click it, choose
   `multiply`, `A` = `6`, `B` = `7`, **Build**.

> The first run is special: Jenkins learns the parameters by reading the
> Jenkinsfile, so the *Build with Parameters* form exists only after a build ran
> once. Until then you only see *Build Now*.

## Expected output

```text
+ python3 calc.py multiply 6 7
42.0
Stage "Show build variables" skipped due to when conditional
Finished: SUCCESS
```

Tick `SHOW_ENV` and the last stage prints `Build 2 of params-demo`.

## Break it

1. **Bad input.** Build with `A` = `2;rm`. What happens? Which stage stops it?
2. **Injection.** Delete the whole `stage('Check input')` from the Jenkinsfile, commit,
   and build with `A` = `1` and `B` = `1 ; echo INJECTED #`. What runs?
   Put the validation back.

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| No *Build with Parameters* button | The job has never run. Click Build Now once. |
| You changed the parameters in the Jenkinsfile but the form is old | The form updates after the next run. Run once, then reload the page. |
| `params.A` is `null` | The build was started in a way that did not set the value (an old build, or an API call missing the name). Provide a `defaultValue` and check for `null`. |
| Job started from the API ignores values | Use `buildWithParameters?NAME=value` and URL-encode the values. |

## Quiz

1. How do you read a parameter named `OPERATION`?
2. Why is it dangerous to put `params.B` straight into a shell command?
3. Name two parameter types.
4. Why does the form not exist before the first build?
5. What does the `Check input` stage do?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 10, Parallel stages](../10-parallel-stages/README.md).
