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

        stage('SAST - Semgrep') {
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

        stage('SAST - SonarQube') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'
                    withSonarQubeEnv('sonarqube') {
                        sh "${scannerHome}/bin/sonar-scanner -Dsonar.projectKey=campus-notes -Dsonar.sources=. -Dsonar.exclusions=.venv/**"
                    }
                }
            }
        }

        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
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
            echo 'Pipeline failed. Check the Semgrep report or the SonarQube dashboard.'
        }
    }
}