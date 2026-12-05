import os
from dotenv import load_dotenv

load_dotenv()

TEMP_DIR = os.getenv('TEMP_FOLDER')
