// A whole pipeline as one step. Use:  calcPipeline(appDir: 'course/app')
def call(Map config = [:]) {
    def appDir = config.appDir ?: '.'
    pipeline {
        agent any
        stages {
            stage('Test') {
                steps {
                    dir(appDir) { script { py '-m unittest -v' } }
                }
            }
            stage('Package') {
                steps {
                    dir(appDir) { script { py 'package.py' } }
                }
            }
        }
    }
}
