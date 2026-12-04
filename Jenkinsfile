pipeline {
    agent any

    environment {
        REGISTRY = "localhost:5000"
        IMAGE_NAME = "anil-demo-app"
        PYTHON = "C:\\Users\\STUDENT\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"
    }

    stages {

        stage('1. Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('2. Application Build & Test') {
            steps {
                bat '''
                    echo Checking Python installation...
                    "%PYTHON%" --version

                    echo Compiling application...
                    "%PYTHON%" -m py_compile app.py

                    echo Python compilation successful!
                '''
            }
        }

        stage('3. Build & Tag Docker Image') {
            steps {
                bat '''
                    docker build -t %REGISTRY%/%IMAGE_NAME%:%BUILD_NUMBER% -t %REGISTRY%/%IMAGE_NAME%:latest .
                '''
            }
        }

        stage('4. Push Image to Registry') {
            steps {
                bat '''
                    docker push %REGISTRY%/%IMAGE_NAME%:%BUILD_NUMBER%
                    docker push %REGISTRY%/%IMAGE_NAME%:latest
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Docker image pushed successfully."
        }

        failure {
            echo "Pipeline failed! Check the console output."
        }
    }
}

