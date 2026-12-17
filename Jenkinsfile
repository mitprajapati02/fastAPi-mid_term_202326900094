pipeline {
    agent any

    stages {
        stage('Build & Test') {
            steps {
                bat 'npm install'
                bat 'npm test'
            }
        }

        stage('Deploy to Render') {
            steps {
                withCredentials([string(credentialsId: 'render-deploy-hook', variable: 'RENDER_HOOK_URL')]) {
                    bat 'curl -f -X POST "%RENDER_HOOK_URL%"'
                }
            }
        }
    }
}
