import yaml
import json
from pathlib import Path

# GROQ 설정
def load_api_key(dir):
    with open(API_KEYS_DIR / dir, "r") as f:
        return json.load(f)["key"]

# config.yaml에서 설정 값 불러오기
def load_config(file_path="config.yaml"):
    with open(file_path, 'r') as file:
        config = yaml.safe_load(file)
    return config

# 설정 값 불러오기
config = load_config()

# API 키 경로
API_KEYS_DIR = Path(__file__).resolve().parent / "api_keys"
GROQ_API_KEY = load_api_key("groq_keys.json")
GROQ_BASE_URL = config['GROQ_BASE_URL']
GROQ_MODEL_NAME = config['GROQ_MODEL_NAME']

OPENROUTER_API_KEY = load_api_key("openrouter_keys.json")
OPENROUTER_URL = config['OPENROUTER_URL']
OPENROUTER_MODEL_NAME = config['OPENROUTER_MODEL_NAME']

SMIC_BASE_URL = config['SMIC_BASE_URL']
SMIC_USERNAME = config['SMIC_USERNAME']
SMIC_PASSWORD = config['SMIC_PASSWORD']

DEVICE_ID = config['DEVICE_ID']

MAX_LIMIT = config['MAX_LIMIT']
DEFAULT_INTERVAL = config['DEFAULT_INTERVAL']

EMBEDDING_MODEL_NAME = config['EMBEDDING_MODEL_NAME']

VARIABLE_DICT = config['VARIABLE_DICT']

TELEGRAM_TOKEN = load_api_key("telegram_keys.json")