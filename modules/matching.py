from sentence_transformers import SentenceTransformer, util
from config import VARIABLE_DICT, EMBEDDING_MODEL_NAME

embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)

def match_variable(user_term):
    """사용자의 입력과 가장 유사한 변수명을 반환합니다."""
    variable_names = list(VARIABLE_DICT.keys())
    descriptions = list(VARIABLE_DICT.values())
    description_embeddings = embedding_model.encode(descriptions, convert_to_tensor=True)
    user_embedding = embedding_model.encode(user_term, convert_to_tensor=True)
    
    scores = util.cos_sim(user_embedding, description_embeddings)
    best_idx = scores.argmax().item()
    matched_var = variable_names[best_idx]
    return matched_var