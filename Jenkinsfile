// Cloud Computing - Task 4: CI/CD pipeline with Jenkins
// Job type: Pipeline -> Pipeline script from SCM (so `checkout scm` resolves the repo).
// Agent: a Linux agent with python3 and git (see RUN_GUIDE.md for the Windows variant).

pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {

        stage('Clone / Pull Repository') {
            steps {
                // Pipeline script from SCM has already cloned the repo; this stage
                // makes the checkout explicit and prints what was pulled.
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Build Project') {
            steps {
                // Isolated environment for the test dependencies.
                // If the agent lacks python3-venv, replace the venv lines with:
                //   sh 'python3 -m pip install --user -r requirements.txt'
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install --upgrade pip'
                sh '.venv/bin/pip install -r requirements.txt'
                // Byte-compile every module: fails the stage on a syntax error.
                sh '.venv/bin/python -m compileall -q src'
            }
        }

        stage('Run Unit Tests') {
            steps {
                sh 'mkdir -p reports'
                // pytest exits non-zero when a test fails, which fails the build.
                sh '.venv/bin/python -m pytest -v --junitxml=reports/junit.xml'
            }
        }
    }

    post {
        always {
            // Publishes the JUnit XML to the "Test Result" page of the build.
            junit allowEmptyResults: false, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'reports/junit.xml', allowEmptyArchive: true
        }
        success {
            echo 'Pipeline finished: repository cloned, project built, unit tests passed.'
        }
        failure {
            echo 'Pipeline failed - check the console output and the Test Result page.'
        }
    }
}
