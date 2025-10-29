from modules.auth import get_auth_token
from modules.data_api import get_data
from modules.llm_interface import analyze_with_llm, parse_question, fallback_response
from modules.matching import match_variable
from modules.visualization import visualize_data
from modules.translator import translate_to_korean

def handle_user_query(user_input, history_text):
    """
    사용자 입력에 따라 intent 파악, 변수 매칭, 데이터 조회 및
    분석/예측/시각화 수행 후 결과 반환.

    Returns:
        dict: {
            "text": 번역된 답변 or 오류 메시지,
            "image": BytesIO 객체 (시각화 이미지) 또는 None,
            "error": 에러 메시지 (있으면)
        }
    """
    result = {
        "text": None,
        "image": None,
        "error": None
    }

    try:
        token = get_auth_token()
        
        try:
            parsed = parse_question(user_input, history_text)
            intent = parsed.get("intent")
            user_var = parsed.get("variable")
            start_time = parsed.get("start_time")
            end_time = parsed.get("end_time")

            # 분석/예측/시각화가 아닌 경우 fallback 처리
            if intent not in ["analysis", "prediction", "visualization"]:
                raise ValueError


            # 변수 매칭
            matched_var = match_variable(user_var)
            # matched_var = 'BarrelZone2_ActualTemp' ###############################
                        
            print('#################')
            print(parsed)            
            print(matched_var)


            data, ts = get_data(token, matched_var, start_time, end_time)

            if not data:
                result["text"] = "❌ 데이터가 없습니다."
                return result

            # intent별 처리
            if intent == "analysis":
                img_buf = visualize_data(data, ts, matched_var)
                analysis_result = analyze_with_llm(data, user_var)
                translated = translate_to_korean(analysis_result)

                result["image"] = img_buf
                result["text"] = translated

            elif intent == "prediction":
                prediction = data[-1] + 10  # Dummy 예측
                translated = translate_to_korean(f"Predicted value is {prediction}")
                result["text"] = translated

            elif intent == "visualization":
                img_buf = visualize_data(data, ts, matched_var)
                result["image"] = img_buf

        except (ValueError, KeyError, TypeError):
            fallback = fallback_response(user_input, history_text)
            translated = translate_to_korean(fallback)
            result["text"] = translated

    except Exception as e:
        result["error"] = str(e)

    return result