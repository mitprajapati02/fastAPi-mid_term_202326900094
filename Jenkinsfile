pipeline {
    agent any

    environment {
        PYTHON_EXE = 'C:\\Users\\praja\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
    }

    stages {
        stage('Build & Test') {
            steps {
                bat '''
                    "%PYTHON_EXE%" -m venv venv
                    call venv\\Scripts\\activate
                    python -m pip install --upgrade pip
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
