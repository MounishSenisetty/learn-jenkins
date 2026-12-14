# Lesson 10: Answers

1. When steps depend on each other, or when they compete for the same limited
   resource (one CPU, one executor).
2. As soon as one branch fails, Jenkins interrupts the other running branches
   and fails the stage.
3. Directly inside a `stage` that has no `steps` of its own.
4. All branches write to the same console at the same time.
5. The number of executors (and CPU/disk) available on the nodes.

## Break it

1. Without `parallel` the run takes the sum: the checks run one after another
   (about the 5 s sleep plus the tests). A real parallel run took about 6.5 s in total
   for the whole build, with the checks stage around 5 s.
2. With `failFast true`: the failing branch ends at once, Jenkins prints
   `Failed in branch Syntax check`, `Sending interrupt signal to process` to the slow
   job, and the whole build ends in a couple of seconds (a similar real test: the
   build lasted about 2 s instead of 20 s). Without `failFast`, the slow branch runs
   to the end (30 s), then the stage fails.
