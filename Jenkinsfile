pipeline {
    agent any
    environment {
        APP_NAME = 'my-first-app'
    }
    stages {
        stage('Build') {
            steps {
                sh 'echo "Building $APP_NAME" > app.txt'
            }
        }
        stage('Test') {
            steps {
                sh 'grep "Building" app.txt'
            }
        }
        stage('Deploy') {
            steps {
                sh 'mkdir -p deploy && cp app.txt deploy/'
            }
        }
    }
    post {
        success { echo 'All stages passed' }
        failure { echo 'Something failed, check the log above' }
    }
}
