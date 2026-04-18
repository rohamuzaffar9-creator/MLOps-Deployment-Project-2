pipeline {
    agent any

    stages {

        stage('Install') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Train Model') {
            steps {
                sh 'python3 train.py'
            }
        }

        stage('Build Docker') {
            steps {
                sh 'docker build -t mlops-app .'
            }
        }

        stage('Run Docker') {
            steps {
                sh 'docker run -d -p 5000:5000 mlops-app'
            }
        }
    }
}
