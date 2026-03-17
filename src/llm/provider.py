from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.language_models import BaseLLM
from src.core.logger import get_logger
from src.core.settings import get_settings

logger = get_logger(__name__)

def get_llm(
    temperature:float = 0.3,
    max_new_tokens:int = 1024,
)  -> BaseLLM:
    
    """ Returns a HuggingFace Inference Endpoint LLM
    Uses the model configures in settings (HF_MODEL_ID)"""
    
    settings = get_settings()
    
    if not settings.huggingface_api_token:
        raise ValueError(
            "HUGGINGFACE_API_TOKEN is not set."
            "Please add it to your .env file. "
        )
        
    logger.info("Initializing Huggingface LLM",model = settings.hf_model_id)
        
    llm = HuggingFaceEndpoint(
        repo_id=settings.hf_model_id,
        huggingfacehub_api_token=settings.huggingface_api_token,
        temperature=temperature,
        max_new_tokens=max_new_tokens,
        task="text-generation",
    )
        
    return llm