pipeline {
    agent any

    environment {
        OPENWEATHER_API_KEY = credentials('openweather-api-key')
        VENV_DIR            = '.venv'
    }

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    parameters {
        choice(
            name: 'MARKER',
            choices: ['smoke', 'regression', 'spacex', 'openweather', 'positive', 'negative', ''],
            description: 'Pytest marker to filter test run (blank = all tests)'
        )
    }

    stages {

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                script {
                    def markerFlag = params.MARKER ? "-m ${params.MARKER}" : ''
                    sh """
                        mkdir -p reports
                        . ${VENV_DIR}/bin/activate
                        pytest tests/ ${markerFlag} \
                            --html=reports/report.html \
                            --self-contained-html \
                            --tb=short \
                            -v
                    """
                }
            }
        }

    }

    post {
        always {
            publishHTML([
                allowMissing:         true,
                alwaysLinkToLastBuild: true,
                keepAll:              true,
                reportDir:            'reports',
                reportFiles:          'report.html',
                reportName:           'Pytest HTML Report',
            ])
        }
        failure {
            echo "Pipeline failed — check the HTML report for details."
        }
        cleanup {
            sh "rm -rf ${VENV_DIR} __pycache__ .pytest_cache"
        }
    }
}
