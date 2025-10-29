import requests
from datetime import datetime
from config import (
    SMIC_BASE_URL,
    DEVICE_ID,
    MAX_LIMIT,
    DEFAULT_INTERVAL
)

def get_data(token, var_name, start_time, end_time):
    headers = {'Authorization': f'Bearer {token}'}
    session = requests.Session()    

    start_ts = int(datetime.strptime(start_time, "%Y-%m-%d %H:%M").timestamp() * 1000)
    end_ts = int(datetime.strptime(end_time, "%Y-%m-%d %H:%M").timestamp() * 1000)    

    total_duration = end_ts - start_ts
    interval = max(1, total_duration // MAX_LIMIT)  # 자동 계산된 interval (ms)

    print(f"Auto interval set to: {interval} ms")    
    # print(start_ts, end_ts)

    url = f"{SMIC_BASE_URL}/api/plugins/telemetry/DEVICE/{DEVICE_ID}/values/timeseries"
    params = {
        'keys': var_name,
        'startTs': start_ts,
        'endTs': end_ts,
        'interval': interval,
        'limit': MAX_LIMIT,
        'agg' : 'AVG', # interval 단위로 평균
        'useStrictDataTypes': 'false'
    }

    response = session.get(url, headers=headers, params=params)

    if response.status_code == 200:
        raw = response.json()
        data = [float(item['value']) for item in raw.get(var_name, [])]
        ts = [int(item['ts']) for item in raw.get(var_name, [])]        
        return data, ts
    else:
        raise Exception(f"Data fetch failed: {response.status_code} {response.text}")