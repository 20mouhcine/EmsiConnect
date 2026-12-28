
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
                echo 'Source code retrieved successfully!'
            }
        }

        stage('Check Docker') {
            steps {
                sh 'docker --version'
                sh 'docker info'
            }
        }

        stage('Build Backend Image') {
            steps {
                sh '''
                    docker build \
                    -t emsiconnect-backend:${BUILD_NUMBER} \
                    -t emsiconnect-backend:latest \
                    ./backend
                '''
            }
        }

        stage('Build Frontend Image') {
            steps {
                sh '''
                    docker build \
                    -t emsiconnect-frontend:${BUILD_NUMBER} \
                    -t emsiconnect-frontend:latest \
                    ./frontend
                '''
            }
        }

        stage('Verify Images') {
            steps {
                sh 'docker images emsiconnect-backend'
                sh 'docker images emsiconnect-frontend'
            }
        }
    }

    post {
        success {
            echo 'EmsiConnect Docker images built successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
