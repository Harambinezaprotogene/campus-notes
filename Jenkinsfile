pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pytest
                '''
            }
        }

        stage('SAST') {
            steps {
                sh '''
                    semgrep scan \
                      --config auto \
                      --exclude .venv \
                      --error \
                      --text-output=semgrep-report.txt \
                      --sarif-output=semgrep-report.sarif
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'semgrep-report.*', allowEmptyArchive: true
        }
        success {
            echo 'No blocking security findings. Code can move on.'
        }
        failure {
            echo 'Pipeline failed. Open Build Artifacts > semgrep-report.txt to see why.'
        }
    }
}