import json
import re
from datetime import datetime
import openai
from config import GROQ_API_KEY, GROQ_BASE_URL, GROQ_MODEL_NAME, OPENROUTER_API_KEY, OPENROUTER_URL, OPENROUTER_MODEL_NAME

# OpenAI client 초기화
client = openai.OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)
# client = openai.OpenAI(api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_URL)

# === 공통 LLM 요청 함수 ===
def get_llm_response(prompt: str, temperature: float = 0.4, system_prompt: str = "You are an expert assistant for analyzing factory data") -> str:
    messages = []
    if system_prompt != None:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        # model=OPENROUTER_MODEL_NAME,
        messages=messages,
        temperature=temperature
    )
    content = response.choices[0].message.content.strip()
    return postprocess_llm_output(content)

# === 공통 후처리 함수 ===
def postprocess_llm_output(text: str) -> str:
    # <think> 같은 태그 제거
    return re.sub(r"<\/?think[^>]*>", "", text, flags=re.IGNORECASE).strip()

# === 분석 요청 ===
def analyze_with_llm(data, variable: str) -> str:
    data_str = ", ".join(map(str, data))
    prompt = f"""
    Below is time-series data for '{variable}':
    {data_str}

    Please analyze this data. Identify key patterns, trends, or anomalies.
    """    
    return get_llm_response(prompt)

# === 사용자 질문 파싱 ===
def parse_question(current_question: str, chat_history: str = "") -> dict:
    current_year = datetime.now().year    
    prompt = f"""
    You are a smart assistant that extracts user intent and information from a question.

    From the question below, extract:
    1. intent: one of ["analysis", "prediction", "visualization", "general"]
    2. variable: variable name to analyze (or null if not mentioned)
    3. start_time: If the user gives a single date like '5/3', assume it's this year ({current_year}) and return '2025-05-03 00:00'.
    If a range like '4/30~5/1' is given, return start_time as '2025-04-30 00:00'.
    If the user says "today", use today's date as start_time with '00:00'.
    If the user says "yesterday", use yesterday's date as start_time with '00:00'.
    4. end_time: For a single date, return '2025-05-03 23:59'.
    For a range, return '2025-05-01 23:59'.
    For "today", use today's date with '23:59'.
    For "yesterday", use yesterday's date with '23:59'.

    Conversation history:
    {chat_history}

    Current question:
    {current_question}

    Respond only in the following JSON format:
    {{
        "intent": "...",
        "variable": "...",
        "start_time": "...",
        "end_time": "..."
    }}
    """
    llm_output = get_llm_response(prompt, system_prompt = None)

    # LLM 응답을 JSON으로 파싱
    parsed_output = parse_json_output(llm_output)    

    return parsed_output

def parse_json_output(output: str) -> dict:
    try:
        json_str = re.search(r"\{.*\}", output, re.DOTALL).group(0)
        return json.loads(json_str)
    except Exception:
        # 잘못된 형식일 경우 fallback intent 반환
        return {
            "intent": "fallback",
            "variable": "",
            "start_time": "",
            "end_time": ""
        }

# === fallback 처리 ===
def fallback_response(question: str, data=None, variable="", history_text: str = "") -> str:
    if data:
        prompt = f"""
        Previous Conversation:
        {history_text}

        User Question: {question}
        Variable: {variable}
        Data: {data}

        Based on the above data and context, provide an appropriate answer.
        """
    else:
        prompt = f"""
        Previous Conversation:
        {history_text}

        User Question: {question}

        Provide a helpful and relevant response based on the context above.
        """
    return get_llm_response(prompt)
