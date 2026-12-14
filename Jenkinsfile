pipeline {
    agent any
    triggers {
        pollSCM('H/2 * * * *')
    }
    environment {
        PATH = "/opt/homebrew/bin:/usr/local/bin:${env.PATH}"
        IMAGE = "learn-jenkins:${env.BUILD_NUMBER}"
    }
    stages {
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v'
            }
        }
        stage('Build image') {
            steps {
                sh 'docker build -t "$IMAGE" .'
            }
        }
        stage('Deploy') {
            options {
                timeout(time: 10, unit: 'MINUTES')
            }
            input {
                message 'Deploy this build?'
                ok 'Deploy'
            }
            steps {
                sh 'docker run --rm "$IMAGE"'
            }
        }
    }
}
