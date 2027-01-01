pipeline {
  agent any
  environment {
    PYTHON_EXE = 'C:\\Users\\LOQ\\AppData\\Local\\Python\\bin\\python.exe'
  }
  stages {
    stage('Checkout') {
      steps {
        git branch: 'main', url: 'https://github.com/cescobarc241-spec/TopicosBI-proyecto-mongodb.git'
      }
    }
    stage('Install') {
      steps {
        bat '''
          if not exist myenv (
            "%PYTHON_EXE%" -m venv myenv || exit /b 1
          )
          myenv\\Scripts\\python.exe -m pip install --upgrade pip || exit /b 1
          myenv\\Scripts\\pip.exe install -r requirements.txt || exit /b 1
        '''
      }
    }
    stage('Verify') {
      steps {
        bat '''
          myenv\\Scripts\\python.exe -c "import pymongo, dotenv, pandas; print(pymongo.__version__, pandas.__version__)" || exit /b 1
        '''
      }
    }
  }
}