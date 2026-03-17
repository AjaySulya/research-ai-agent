from pydantic_settings import BaseSettings
from pydantic import Field
from functools import lru_cache

class Settings(BaseSettings):
    # App
    app_env : str = Field(default="development",alias = "APP_ENV")
    log_level: str = Field(default="INFO",alias="LOG_LEVEL")
    cache_dir: str = Field(default="data/research_cache",alias="CACHE_DIR")
    
    
    # huggingface
    huggingface_api_token:str = Field(default="",alias="HUGGINGFACE_API_TOKEN")
    hf_model_id:str = Field(default="mistralai/Mistral-7B-Instruct-v0.3",alias="HF_MODEL_ID")
    hf_embedding_model_id:str = Field(default="sentence-transformers/all-MiniLM-L6-v2",alias="HG_EMBEDDING_MODEL_ID")
    
    # Tavily
    tavily_api_key:str = Field(default="",alias="TAVILY_API_KEY")
    
    # Research agent
    max_search_results:str = Field(default=5,alias="MAX_SEARCH_RESULT")
    max_search_to_read:str = Field(default=3,alias="MAX_SEARCH_TO_READ")
    max_token_per_summary:int = Field(default=500,alias="MAX_TOKEN_PER_SUMMARY")
    report_max_token:int = Field(default=2000,alias="REPORT_MAX_TOKEN")
    
    model_config = {"env_file": ".env","populate_by_name":True}
    
    
@lru_cache
def get_settings() -> Settings:
    return Settings()
    