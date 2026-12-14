# Lesson 16: Answers

1. Authentication = *who are you* (login). Authorization = *what may you do*
   (permissions).
2. Build code then never runs next to Jenkins' configuration, secrets and keys,
   and a bad build cannot easily take the controller down. Agents isolate it.
3. A crumb is a one-time token that proves a request came from a genuine Jenkins
   page (CSRF protection). Scripts can use an **API token** instead.
4. It stops pipeline code from calling arbitrary Java/Groovy methods (for example
   reading Jenkins internals) unless an administrator approved that exact signature.
5. Stop Jenkins and set `<useSecurity>false</useSecurity>` in `config.xml`
   (lab only), or restore a backup.

## Break it

1. `403` for both. `dev` has only Read/Build; the refusal is correct (least privilege).
2. Approval lets pipeline authors call `Jenkins.get()`, which hands them the Jenkins
   object itself and from there much more than a build should reach. It is a
   security decision, not a convenience. Clear approvals afterwards.
3. The build stays queued/stuck at `[Pipeline] node` until a node with a free executor
   is online. It waits; it does not fail.
