import streamlit as st
from modules.auth import get_auth_token
from modules.data_api import get_data
from modules.llm_interface import analyze_with_llm, parse_question
from modules.matching import match_variable
from modules.visualization import visualize_data

# 사용 예시
# user_input = "5월 7일 오후 4시부터 5시까지 생산량 분석해줘"
user_input = "5월 15일 가동온도 그려줘"

token = get_auth_token()
parsed = parse_question(user_input)
intent = parsed["intent"]
user_var = parsed["variable"]
start_time = parsed["start_time"]
end_time = parsed["end_time"]

# matched_var = match_variable(user_var)
matched_var = 'BarrelZone2_ActualTemp' ###############################
data, ts = get_data(token, matched_var, start_time, end_time)
visualize_data(data, ts, matched_var)

if intent == "analysis":
    result = analyze_with_llm(data, user_var)    
elif intent == "prediction":
    prediction = data[-1] + 10  # Dummy 예측    
elif intent == "visualization":
    buf = visualize_data(data)    
else:
    print("알 수 없는 요청입니다.")
