import requests
from config import SMIC_BASE_URL, SMIC_USERNAME, SMIC_PASSWORD

def get_auth_token():
    """SMIC 플랫폼에 로그인하고 Bearer 토큰을 반환합니다."""
    login_url = f"{SMIC_BASE_URL}/api/auth/login"
    payload = {
        "username": SMIC_USERNAME,
        "password": SMIC_PASSWORD,
    }

    session = requests.Session()
    response = session.post(login_url, json=payload)

    if response.status_code == 200:
        token = response.json().get("token")
        return token
    else:
        raise Exception(f"Login failed: {response.status_code} {response.text}")