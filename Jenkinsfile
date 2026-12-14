pipeline {
    agent any
    triggers {
        pollSCM('H/2 * * * *')
    }
    stages {
        stage('Build') {
            steps {
                sh 'python3 -m py_compile app.py'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v'
            }
        }
        stage('Package') {
            steps {
                sh 'tar -czf app.tar.gz app.py'
                archiveArtifacts artifacts: 'app.tar.gz'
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
                sh 'mkdir -p deploy && tar -xzf app.tar.gz -C deploy && python3 deploy/app.py'
            }
        }
    }
}
