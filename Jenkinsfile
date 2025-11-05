pipeline {
    agent any
    
    environment {
        APP_NAME = 'ai-text-editor'
        DOCKER_REGISTRY = ''
    }
    
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/leeshalulu/ai-text-editor.git'
            }
        }
        
        stage('Test') {
            steps {
                sh '''
                    python3 -m pytest tests/ -v
                    python3 -m flake8 app/
                '''
            }
        }
        
        stage('Build Docker Image') {
            steps {
                script {
                    docker.build("${APP_NAME}:${env.BUILD_ID}")
                }
            }
        }
        
        stage('Deploy with Ansible') {
            steps {
                ansiblePlaybook(
                    playbook: 'ansible/playbooks/deploy.yml',
                    inventory: 'ansible/inventory',
                    credentialsId: 'ssh-key',
                    extras: '--extra-vars "deploy_env=production"'
                )
            }
        }
        
        stage('Integration Test') {
            steps {
                sh '''
                    sleep 30  # Wait for app to start
                    curl -f http://localhost:5000/ || exit 1
                '''
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        success {
            emailext (
                subject: "SUCCESS: Job ${env.JOB_NAME} - Build ${env.BUILD_NUMBER}",
                body: "The build completed successfully.\nCheck: ${env.BUILD_URL}",
                to: "dev-team@example.com"
            )
        }
        failure {
            emailext (
                subject: "FAILED: Job ${env.JOB_NAME} - Build ${env.BUILD_NUMBER}",
                body: "The build failed.\nCheck: ${env.BUILD_URL}",
                to: "dev-team@example.com"
            )
        }
    }
}
