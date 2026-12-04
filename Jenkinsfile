pipeline {
    agent any

    environment {
        DOCKER_REPO = 'anandhuk1902/my-flask-app'
        CONTAINER_NAME = 'flask-web-app'
        DOCKERHUB_CREDS = credentials('dockerhub-creds')
    }

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh "docker build -t ${DOCKER_REPO}:${BUILD_NUMBER} -t ${DOCKER_REPO}:latest ."
            }
        }

        stage('Push to Docker Hub') {
            steps {
                sh """
                    echo "${DOCKERHUB_CREDS_PSW}" | docker login -u "${DOCKERHUB_CREDS_USR}" --password-stdin
                    docker push ${DOCKER_REPO}:${BUILD_NUMBER}
                    docker push ${DOCKER_REPO}:latest
                    docker logout
                """
            }
        }

        stage('Deploy on EC2') {
            steps {
                sh """
                    docker pull ${DOCKER_REPO}:latest
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d \
                      --name ${CONTAINER_NAME} \
                      --restart unless-stopped \
                      -p 127.0.0.1:5000:5000 \
                      ${DOCKER_REPO}:latest
                """
            }
        }
    }
}
