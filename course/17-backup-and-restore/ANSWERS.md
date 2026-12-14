# Lesson 17: Answers

1. In `JENKINS_HOME` (`/var/jenkins_home` in the Docker image).
2. `credentials.xml` holds encrypted values; the keys that decrypt them are in
   `secrets/` and `secret.key`. Without the keys the values cannot be read.
3. `workspace/` (rebuilt by the next build), `caches/`, `logs/`, `war/` (recreated
   by Jenkins).
4. By restoring it somewhere else and checking that Jenkins starts, jobs and
   users exist, and a credential-using build works.
5. It contains the encrypted secrets *and* the keys to decrypt them, plus job
   configuration. Anyone who gets it can recover your secrets.

## Break it

The build still says `SUCCESS`, which is the dangerous part: the credential exists
but cannot be decrypted, so the pipeline receives the encrypted text instead of the
real value. Real run: `token length: 78` instead of `21`, and the log also shows
`identity.key.enc is corrupted ... BadPaddingException` on startup. Always restore
`secrets/` and `secret.key`. After a restore, test with a credentials job.
