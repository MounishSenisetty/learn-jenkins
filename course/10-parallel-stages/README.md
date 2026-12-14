# Lesson 10: Parallel stages

**Time:** 1 hour. **Needs:** [Lesson 05](../05-build-and-test/README.md).

## Goal

Run independent work at the same time to make a build faster, and stop early when one
branch fails.

## The idea

By default stages run one after another. If two jobs do not depend on each other
(unit tests and a syntax check), run them **in parallel**: the total time becomes
that of the slowest, not the sum.

```groovy
stage('Checks') {
    failFast true          // stop the other branches as soon as one fails
    parallel {
        stage('A') { steps { ... } }
        stage('B') { steps { ... } }
    }
}
```

Parallel branches normally share one node (one executor), because the whole
pipeline holds it. If each branch had its own `agent`, each would need a free
executor, and could wait in the queue (lesson 11).

## Files in this folder

- [`Jenkinsfile`](Jenkinsfile): unit tests, a syntax check and a 5-second pretend job in parallel.

## Steps

1. New job `parallel-demo` (**Pipeline script from SCM**, `*/lab`, Script Path
   `course/10-parallel-stages/Jenkinsfile`). **Build Now**.
2. Open the build and the **Stages** view (or *Pipeline Overview*), and the
   **Console Output**.

## Expected output

The three branches' log lines are mixed together, with timestamps:

```text
[2026-12-14T07:36:00.351Z] + python3 -c import time; print('working...'); time.sleep(5); print('done')
[2026-12-14T07:36:00.669Z] + python3 -m unittest -v
...
[2026-12-14T07:36:00.686Z] + python3 -m py_compile calc.py package.py run_tests.py
[2026-12-14T07:36:05.849Z] working...
[2026-12-14T07:36:05.849Z] done
[2026-12-14T07:36:05.980Z] All parallel stages passed.
Finished: SUCCESS
```

Note the whole checks stage took about 5 seconds, not 5 + the others.
In the stage view the three boxes sit side by side.

## Break it

1. **Compare.** Take away the `parallel { }` wrapper (make three normal stages in a
   row). How long does the build take now?
2. **failFast.** Add `exit 1` as a step to *Syntax check* (for example
   `script { py '-c "import sys; sys.exit(1)"' }`). Keep `failFast true`.
   Make the slow job `time.sleep(30)`. How long does the build last, and what happens
   to the slow job? Then remove `failFast true`. What changes?

## Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Undefined section "parallel"` / `Expected one of "steps", "stages", or "parallel"` | `parallel` must be directly inside a `stage`, and that stage has no `steps`. |
| Log lines from different branches are mixed up | That is how parallel logs work. In the stage view click a branch to see only its log. |
| Branches are not faster | They compete for the same CPU, disk or one executor, or they wait on each other. Parallel helps most for waiting-bound or separate-machine work. |
| A branch is stuck "waiting for executor" | You gave branches their own `agent`; not enough executors. Add executors/agents ([lesson 11](../11-agents/README.md)). If the *pipeline* already holds the only executor of a label, a stage asking for the same label waits forever. |

## Quiz

1. When does running in parallel *not* help?
2. What does `failFast true` do?
3. Where may `parallel` be written?
4. Why are the log lines mixed?
5. What decides how many things can really run at once?

Answers: [ANSWERS.md](ANSWERS.md). Next: [Lesson 11, Agents](../11-agents/README.md).
