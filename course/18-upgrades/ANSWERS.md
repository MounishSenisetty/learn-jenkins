# Lesson 18: Answers

1. Weekly: a new release about every week, newest features. LTS: a stable baseline
   chosen every 12 weeks, then only bug and security fixes. Use LTS for real work.
2. Read the upgrade guide and changelog (check the Java version); back up
   `JENKINS_HOME`; try the upgrade on a copy first.
3. A new version may change the data format and plugins. The old version cannot be
   trusted to understand it. The safe rollback is restoring the backup taken before
   the upgrade.
4. Java 21 or newer (check the official Java requirements page for current
   versions).
5. Jenkins starts; the version in the footer is the new one; jobs, users and
   credentials are present; a real build passes; plugin updates were applied; the
   log has no `SEVERE` entries you do not understand.

## Break it

1. The old Jenkins starts, but the log shows
   `SEVERE ... Failed Loading plugin Configuration as Code Plugin ...` in the lab
   run, and the job gets build **#3** (it carries on from the *upgraded* data's
   numbering). It "works" but is in a state nobody tested. Not a rollback.
2. The job gets build **#2**, because the restored data is exactly the state from
   before the upgrade (one earlier build). That is a true rollback.
