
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
            }
        }

        stage('Backend Dependencies') {
            steps {
                dir('backend') {
                    sh '''
                        python -m pip install --upgrade pip
                        python -m pip install -r requirements.txt
                    '''
                }
            }
        }

        stage('Backend Mock Tests') {
            steps {
                dir('backend') {
                    sh 'python manage.py test api'
                }
            }
        }

        stage('Frontend Quality Checks') {
            steps {
                dir('frontend') {
                    sh '''
                        npm ci
                        npm run lint
                        npm run build
                    '''
                }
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

                        docker tag emsiconnect-backend:${BUILD_NUMBER} \
                            "$DH_USER/emsiconnect-backend:${BUILD_NUMBER}"

                        docker tag emsiconnect-backend:latest \
                            "$DH_USER/emsiconnect-backend:latest"

                        docker tag emsiconnect-frontend:${BUILD_NUMBER} \
                            "$DH_USER/emsiconnect-frontend:${BUILD_NUMBER}"

                        docker tag emsiconnect-frontend:latest \
                            "$DH_USER/emsiconnect-frontend:latest"

                        docker push "$DH_USER/emsiconnect-backend:${BUILD_NUMBER}"
                        docker push "$DH_USER/emsiconnect-backend:latest"
                        docker push "$DH_USER/emsiconnect-frontend:${BUILD_NUMBER}"
                        docker push "$DH_USER/emsiconnect-frontend:latest"

                        docker logout
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'CI successful: tests passed and Docker images published.'
        }
        failure {
            echo 'CI failed. Docker images were not published.'
        }
        always {
            echo 'EmsiConnect CI pipeline finished.'
        }

        
    }
}
