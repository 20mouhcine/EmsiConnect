
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {
        DOCKERHUB_USER = 'mouhcine884'
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }

        stage('Check Docker') {
            steps {
                sh 'docker --version'
            }
        }

        stage('Build Backend Image') {
            steps {
                sh """
                    docker build \
                    -t ${DOCKERHUB_USER}/emsiconnect-backend:${BUILD_NUMBER} \
                    -t ${DOCKERHUB_USER}/emsiconnect-backend:latest \
                    ./backend
                """
            }
        }

        stage('Build Frontend Image') {
            steps {
                sh """
                    docker build \
                    -t ${DOCKERHUB_USER}/emsiconnect-frontend:${BUILD_NUMBER} \
                    -t ${DOCKERHUB_USER}/emsiconnect-frontend:latest \
                    ./frontend
                """
            }
        }

        stage('Push Images to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DH_USER',
                        passwordVariable: 'DH_TOKEN'
                    )
                ]) {
                    sh '''
                        echo "$DH_TOKEN" | docker login \
                            -u "$DH_USER" --password-stdin

                        docker push "$DH_USER/emsiconnect-backend:$BUILD_NUMBER"
                        docker push "$DH_USER/emsiconnect-backend:latest"

                        docker push "$DH_USER/emsiconnect-frontend:$BUILD_NUMBER"
                        docker push "$DH_USER/emsiconnect-frontend:latest"

                        docker logout
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Both EmsiConnect images were published successfully!'
        }
        failure {
            echo 'Pipeline failed. Check the console output.'
        }
    }
}
