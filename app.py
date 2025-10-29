import streamlit as st
import time

from PIL import Image
from modules.query_handler import handle_user_query

# 페이지 설정
st.set_page_config(page_title="SMIC AI Agent", layout="centered")
st.title("🏭 SMIC 데모공장 AI Agent")

# 사이드바 구성
with st.sidebar:
    st.image(Image.open("assets/KETI_CI.png"), use_container_width=True)
    st.image(Image.open("assets/ENGEL_injection.jpg"), caption="ENGEL 사출기 이미지", use_container_width=True)
    st.subheader("ENGEL 사출기")
    st.write("""
        ENGEL 사출기는 고성능 정밀 사출성형기로,  
        정확한 온도, 압력, 속도 제어를 통해 정밀한 플라스틱 제품을 안정적으로 생산할 수 있습니다.  
        자동화 및 디지털 제어 기술이 탑재되어 있어 생산성 향상과 에너지 효율 최적화에 탁월하며, 자동차, 전자, 의료기기 등 다양한 산업 분야에서 널리 사용됩니다.
    """)

# 세션 상태 초기화
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 채팅 기록 출력
for chat in st.session_state.chat_history:
    with st.chat_message("user"):
        st.markdown(chat["user"])
    with st.chat_message("assistant"):
        if chat.get("image"):
            st.image(chat["image"], caption="시각화 결과", use_container_width=True)
        if chat.get("bot"):
            st.markdown(chat["bot"])

# 사용자 입력 처리
user_input = st.chat_input("질문을 입력하세요 (예: 5월 7일 오후 4시부터 5시까지 가동 온도 분석해줘.)")
if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # 최근 대화 3개를 문자열로 구성해 전달
    history_text = ""
    for chat in st.session_state.chat_history[-7:]:
        user = chat.get("user", "")
        bot = chat.get("bot", "")
        history_text += f"User: {user}\nAssistant: {bot}\n"
    
    ##########################
    print(history_text)    

    with st.chat_message("assistant"):
        with st.spinner("📊 데이터 분석 중..."):
            result = handle_user_query(user_input, history_text)

        if result.get("error"):
            st.error(f"오류 발생: {result['error']}")
        else:
            if result.get("image"):
                st.image(result["image"], caption="시각화 결과", use_container_width=True)
            if result.get("text"):
                # 스트리밍 효과 구현
                response_placeholder = st.empty()
                full_response = result["text"]
                displayed_text = ""

                for char in full_response:
                    displayed_text += char
                    response_placeholder.markdown(displayed_text)
                    time.sleep(0.005)  # 타이핑 속도 조절                

    st.session_state.chat_history.append({
        "user": user_input,
        "bot": result.get("text"),
        "image": result.get("image")
    })

    