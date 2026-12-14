pipeline {
    agent any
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
    }
}
