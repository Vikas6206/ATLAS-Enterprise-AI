import os
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.config import settings
from dotenv import load_dotenv

load_dotenv()

settings = settings()

assert settings.aws_access_key_id == os.getenv('AWS_ACCESS_KEY_ID')
print("AWS_ACCESS_KEY_ID:", settings.aws_access_key_id)


