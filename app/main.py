import subprocess
import threading
import time
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

from dotenv import load_dotenv
load_dotenv()
logger = get_logger(__name__)
def run_backend():
    
    try:
        logger.info("Starting API ")
        subprocess.run(["uvicorn", "app.backend.api:app", "--host", "127.0.0.1", "--port", "9999"], check=True)
    except CustomException as e:
        logger.error("Could not start API")
        raise CustomException("Failed to start API",e)

def run_frontend():
    try:
        logger.info("Starting backend")
        subprocess.run(["streamlit", "run", "app/frontend/ui.py"], check=True)
    except CustomException as e:
        logger.error("Could not UI")
        raise CustomException("Failed to laucnh UI",e)

if __name__ == "__main__":
    try:
        threading.Thread(target=run_backend).start()
        time.sleep(5)
        run_frontend()
    except CustomException as e:
        logger.exception(f"exception has occured: {str(e)}")