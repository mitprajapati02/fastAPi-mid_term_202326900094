pipeline {
    agent any

    stages {
        stage('Build & Test') {
            steps {
                // Replace with your stack's build and test commands
                sh 'npm install'
                sh 'npm test'
            }
        }

        stage('Deploy to Render') {
            when {
                branch 'main'
            }
            steps {
                withCredentials([string(credentialsId: 'render-deploy-hook', variable: 'RENDER_HOOK_URL')]) {
                    sh 'curl -f -X POST "$RENDER_HOOK_URL"'
                }
            }
        }
    }
}
