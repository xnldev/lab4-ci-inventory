pipeline {
    options { timestamps() }
    agent none

    stages {
        stage('Check scm') {
            agent any
            steps {
                checkout scm
            }
        }

        stage('Build') {
            agent any
            steps {
                echo "Building project #${env.BUILD_NUMBER}..."
                echo "Build completed."
            }
        }

        stage('Test') {
            agent {
                docker {
                    image 'python:3.11-alpine'
                    args '-u root --network host'
                }
            }
            steps {
                sh 'pip install --no-cache-dir Flask requests unittest-xml-reporting'
                sh 'python run_tests.py'
            }
            post {
                always {
                    junit 'test-reports/*.xml'
                }
                success {
                    echo "Application testing successfully completed!"
                }
                failure {
                    echo "Oooppss!!! Tests failed!"
                }
            }
        }

        stage('Build & Push Docker Image') {
            agent any
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin'
                    sh 'docker build --network=host -t "$DOCKER_USER/lab4-ci-inventory:${BUILD_NUMBER}" -t "$DOCKER_USER/lab4-ci-inventory:latest" .'
                    sh 'docker push "$DOCKER_USER/lab4-ci-inventory:${BUILD_NUMBER}"'
                    sh 'docker push "$DOCKER_USER/lab4-ci-inventory:latest"'
                    sh 'docker logout'
                }
            }
        }
    }
}
