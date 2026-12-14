pipeline {
    agent any
    triggers {
        pollSCM('H/2 * * * *')
    }
    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }
    stages {
        stage('Build') {
            steps {
                sh 'python3 -m py_compile app.py'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v > test.log 2>&1 || { cat test.log; exit 1; }; cat test.log'
            }
        }
        stage('Run') {
            steps {
                sh 'python3 app.py'
            }
        }
        stage('Package') {
            steps {
                sh 'tar -czf app.tar.gz app.py'
                archiveArtifacts artifacts: 'app.tar.gz'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'test.log', allowEmptyArchive: true
        }
    }
}
