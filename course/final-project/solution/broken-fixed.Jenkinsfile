// Final project, Part B: the broken pipeline with all four bugs fixed.
def py(String args) { if (isUnix()) { sh "python3 ${args}" } else { bat "python ${args}" } }

pipeline {
    agent none
    stages {
        stage('Test') {
            agent { label 'python' }
            steps {
                dir('course/final-project/starter') { script { py 'run_tests.py' } }
            }
            post {
                always { junit 'course/final-project/starter/test-results/*.xml' }
            }
        }
        stage('Docs check') {
            agent { label 'python' }
            steps {
                dir('course/final-project/starter') { script { py 'check_docs.py' } }
            }
        }
        stage('Token check') {
            agent { label 'python' }
            steps {
                withCredentials([string(credentialsId: 'final-token', variable: 'TOKEN')]) {
                    script { py '''-c "import os; print('token length:', len(os.environ['TOKEN']))"''' }
                }
            }
        }
        stage('Image') {
            agent { label 'docker' }
            steps {
                dir('course/final-project/starter') {
                    sh 'docker build -t wordstats-broken:$BUILD_NUMBER .'
                }
            }
        }
    }
}
