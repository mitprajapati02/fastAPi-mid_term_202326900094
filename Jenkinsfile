pipeline {
    agent any

    stages {
        stage('Build & Test') {
            steps {
                bat '''
                    python -m venv venv
                    call venv\\Scripts\\activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    python -m compileall .
                '''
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
