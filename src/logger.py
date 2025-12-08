import logging
import os
from datetime import datetime
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
logs_dir = os.path.join(os.getcwd(), "logs")
os.makedirs(logs_dir, exist_ok=True)
LOG_FILE_PATH = os.path.join(logs_dir, LOG_FILE)
for handler in logging.root.handlers[:]:
    logging.root.removeHandler(handler)
file_handler = logging.FileHandler(LOG_FILE_PATH)
formatter = logging.Formatter("[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s")
file_handler.setFormatter(formatter)
logging.root.addHandler(file_handler)
logging.root.setLevel(logging.INFO)
logging.info("Logging has started!")
