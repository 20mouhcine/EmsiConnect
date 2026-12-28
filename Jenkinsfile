
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code retrieved successfully!'
            }
        }

        stage('Verify project structure') {
            steps {
                sh 'ls -la'
                sh 'ls -la backend'
                sh 'ls -la frontend'
            }
        }

        stage('Pipeline success') {
            steps {
                echo 'EmsiConnect CI pipeline is working!'
            }
        }
    }
}
