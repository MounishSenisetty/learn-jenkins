// Run Python on any system. Use in a Jenkinsfile as:  py '-m unittest'
def call(String args) {
    if (isUnix()) {
        sh "python3 ${args}"
    } else {
        bat "python ${args}"
    }
}
