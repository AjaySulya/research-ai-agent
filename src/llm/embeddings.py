from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.embeddings import Embeddings
from src.core.settings import get_settings
from src.core.logger import get_logger

logger = get_logger(__name__)


_embeddings_instance : HuggingFaceEmbeddings | None = None


def get_embeddings() -> Embeddings:
    """ Returns the Singleton Huggingface embeddings instance .
    Uses the sentence-transformer for local embeddings generation."""
    
    global _embeddings_instance
    
    if _embeddings_instance is None:
        settings = get_settings()
        logger.info(
            "Initializing embedding model.",
            model = settings.hf_embedding_model_id,
        )
        
        _embeddings_instance = HuggingFaceEmbeddings(
            model_name = settings.hf_embedding_model_id,
            model_kwagrs = {"device": "cpu"},
            encode_kwagrs = {"normalize_embeddings": True},
        )
        
    return _embeddings_instance
