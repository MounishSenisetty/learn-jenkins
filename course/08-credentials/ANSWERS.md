# Lesson 08: Answers

1. Git keeps history forever and the repository is readable by many people (and
   public repos by everyone). A secret in a file is leaked and cannot be taken back;
   you must replace the secret.
2. `****`.
3. If the secret is transformed (reversed, base64, split in pieces) or written to a
   file, Jenkins no longer recognises it.
4. With single quotes the *shell* expands the variable at run time, so the secret
   never becomes part of the script text Jenkins builds. With double quotes Groovy
   inserts it first and Jenkins warns:
   `A secret was passed to "sh" using Groovy String interpolation, which is insecure.`
5. That an exactly matching ID exists (case, spelling), and that its scope/folder
   lets this job see it.

## Break it

1. The log shows the reversed secret in clear text: `321-eulav-terces-omed`. Masking
   hides only the exact value. Treat any secret that reached a log as leaked.
2. `ERROR: Could not find credentials entry with ID 'demo-tokn'` and `FAILURE`.
3. `Warning: A secret was passed to "sh" using Groovy String interpolation, which
   is insecure.` (Real run.) The line `+ echo using ****` is still masked, but the
   secret had been put into the script text.
