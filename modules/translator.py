from config import GROQ_API_KEY, GROQ_BASE_URL
import openai
import re

client = openai.OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)

def translate_to_korean(text):
    prompt = f"""
    Translate the following text into natural and fluent Korean. 
    Do not explain anything. Only return the translated Korean text without any extra commentary, tags, or formatting.

    ---
    {text}
    """
    response = client.chat.completions.create(
        model = "qwen/qwen3-32b",
        messages = [{"role": "user", "content": prompt}],
        temperature = 0.3
    )
    raw_content = response.choices[0].message.content.strip()    
    cleaned_content = re.sub(r"<think>.*?</think>", "", raw_content, flags=re.DOTALL | re.IGNORECASE)
    
    return cleaned_content


# import transformers
# import torch

# # 모델 불러오기 (최초 한 번만 로드되도록 전역에 선언)
# model_id = "MLP-KTLim/llama-3-Korean-Bllossom-8B"
# pipeline = transformers.pipeline(
#     "text-generation",
#     model=model_id,
#     model_kwargs={"torch_dtype": torch.float16},
#     device_map="auto"
# )
# pipeline.model.eval()

# # 번역 함수
# def translate_to_korean(text: str) -> str:
#     system_prompt = (
#         "You are a helpful AI assistant. Please answer the user's questions kindly. "
#         "당신은 유능한 AI 어시스턴트입니다. 사용자의 질문에 대해 친절하게 답변해주세요."
#     )

#     instruction = f"Please translate the following text into natural and fluent Korean:\n{text}"

#     messages = [
#         {"role": "system", "content": system_prompt},
#         {"role": "user", "content": instruction}
#     ]

#     # LLaMA-3 형식 채팅 템플릿 적용
#     prompt = pipeline.tokenizer.apply_chat_template(
#         messages,
#         tokenize=False,
#         add_generation_prompt=True
#     )

#     # 종료 조건 설정
#     terminators = [
#         pipeline.tokenizer.eos_token_id,
#         pipeline.tokenizer.convert_tokens_to_ids("<|eot_id|>")
#     ]

#     # 모델 실행
#     outputs = pipeline(
#         prompt,
#         max_new_tokens=256,
#         temperature=0.5,
#         top_p=0.9,
#         eos_token_id=terminators,
#         do_sample=True
#     )

#     # 결과 추출 및 전처리
#     generated_text = outputs[0]["generated_text"][len(prompt):]    

#     return generated_text
