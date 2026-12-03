pipeline {
    agent any
    environment {
        APP_NAME = "app-securedev"
        NET_NAME = "lab-devsecops_devsecops-net"
    }
    stages {
        stage('1. Construccion') {
            steps {
                sh 'docker build -t ${APP_NAME}:latest .'
            }
        }
        stage('2. Despliegue Pruebas') {
            steps {
                sh 'docker rm -f ${APP_NAME}-test || true'
                sh 'docker run -d --name ${APP_NAME}-test --network ${NET_NAME} -p 5000:5000 ${APP_NAME}:latest'
                sh 'sleep 5'
            }
        }
        stage('3. Pruebas Seguridad OWASP ZAP') {
    steps {
        sh '''
        docker run --rm -u 0 --network ${NET_NAME} -v /c/Users/matia/OneDrive/Escritorio/lab-devsecops:/zap/wrk/:rw \
        ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
        -t http://${APP_NAME}-test:5000 -r zap_report.html || true
        cp /c/Users/matia/OneDrive/Escritorio/lab-devsecops/zap_report.html . || true
        '''
    }
}
        stage('4. Despliegue Produccion') {
            steps {
                sh 'docker rm -f ${APP_NAME}-prod || true'
                sh 'docker run -d --name ${APP_NAME}-prod --network ${NET_NAME} -p 8000:5000 ${APP_NAME}:latest'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'zap_report.html', allowEmptyArchive: true
        }
    }
}
