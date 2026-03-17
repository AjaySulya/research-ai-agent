from langchain_core.language_models import BaseLLM
from src.agents.research_agent.prompts import SUMMARIZE_PROMPT
from src.core.logger import get_logger
from src.core.settings import get_settings

logger = get_logger(__name__)

class Summarizer:
    def __init__(self,llm : BaseLLM):
        self.llm = llm # llm for summaring
        self.settings = get_settings() # settings for the max token 
        self.chain = SUMMARIZE_PROMPT | self.llm # this is chain pipeline
        
        
    def summarize(self,content: str,topic: str,url: str = "") -> str:
        """Summarize the piece of text with respect to the research topic."""
        if not content.strip():
            return ""
        
        # trim content if it too long to avoid the overflow 
        max_chars = self.settings.max_token_per_summary * 4
        trimmed =  content[:max_chars]
        
        logger.info("Summarizing content",topic=topic,url=url,chars = len(trimmed))
        
        try:
            result = self.chain.invoke({"content":trimmed,"topic":topic})
            summary = result.strip() if isinstance(result,str) else str(result).strip()
            logger.info("Summary complete", url=url, summary_len=len(summary))
            
            return summary
        
        except Exception as e:
            logger.error("Summarization failed", url=url, error=str(e))
            # return trancate snipet error
            return trimmed[:500] + "..."
            