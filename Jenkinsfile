pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    environment {
        APP_NAME      = 'python-webapp'
        IMAGE_NAME    = 'python-webapp'
        CONTAINER_NAME = 'python-webapp'
        DOCKER_NETWORK = 'app-net'
        APP_PORT      = '8000'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Lint & Test') {
            steps {
                sh 'docker build --target test -t ${IMAGE_NAME}:test-${BUILD_NUMBER} .'
            }
            post {
                always {
                    sh 'docker rmi -f ${IMAGE_NAME}:test-${BUILD_NUMBER} || true'
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build --target runtime -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker network inspect ${DOCKER_NETWORK} >/dev/null 2>&1 || docker network create ${DOCKER_NETWORK}
                    docker rm -f ${CONTAINER_NAME} >/dev/null 2>&1 || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        --network ${DOCKER_NETWORK} \
                        -p ${APP_PORT}:8000 \
                        --restart unless-stopped \
                        -e APP_NAME=${APP_NAME} \
                        -e APP_VERSION=${BUILD_NUMBER} \
                        -e APP_ENV=production \
                        ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Verify Health') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if curl -sf http://${CONTAINER_NAME}:8000/health; then
                            echo ""
                            echo "Deployment healthy on attempt ${i}"
                            exit 0
                        fi
                        sleep 2
                    done
                    echo "Health check failed!"
                    docker logs ${CONTAINER_NAME} || true
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo "Deployed ${APP_NAME} build #${BUILD_NUMBER} -> http://localhost:${APP_PORT}"
        }
        failure {
            echo "Pipeline failed for build #${BUILD_NUMBER}"
        }
    }
}
