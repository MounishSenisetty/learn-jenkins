# A practice agent: the official inbound agent plus Python 3 and Git.
# It runs as the non-root user "jenkins" that the base image provides. Keep it that way.
FROM jenkins/inbound-agent:latest-jdk21
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 git \
 && rm -rf /var/lib/apt/lists/* \
 && git config --system --add safe.directory '*'   # lab only: repos mounted from your computer have another owner
USER jenkins
