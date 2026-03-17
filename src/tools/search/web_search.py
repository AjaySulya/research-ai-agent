from dataclasses import dataclass
from tavily import TavilyClient
from tenacity import retry,stop_after_attempt,wait_exponential

from src.core.settings import get_settings
from src.core.logger import get_logger

logger = get_logger(__name__)

@dataclass 
class SearchResult:
    title:str
    url:str
    snippet:str
    score:float = 0.0


class WebSearchTool:
    def __init__(self):
        settings = get_logger()
        
        if not settings.tavily_api_key:
            raise ValueError(
                "TAVILY API KEY not set"
                "Please add it to your .env file."
            )
        
        self.client = TavilyClient(api_key=settings.tavily_api_key)
        self.max_result = settings.max_search_results
    """ yha mene @retry decorator  use kiya he kisse me search method me retry ki behaviour ko inherit kar lu
    isse mera search method jo he retry karega specific time tak"""   
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1,min=3,max=10),
    )
    
    def search(self,query:str) -> list[SearchResult]:
        """Search the web for given query and return structure results."""
        
        logger.info("Performing web Search",query=query)
        
        try:
            # respomse store karna he client object se 
            response = self.client.search(
                query=query,
                max_results=self.max_result,
                search_depth="advanced",
                include_answer=False,
                include_raw_content=False,
            )
            
            # List comprehension response me se searchResult dataclass ko list me store karta he
            results = [
            SearchResult(
                title=r.get("title",""),
                url=r.get("url",""),
                snippet=r.get("content",""),
                score=r.get("score",0.0),
            ) 
            for r in response.get("results",[])
            ]   
                
            logger.info("Search completed",query = query,num_results=len(results))
            return results # ye result he 
            
        
        except Exception as exc:
            logger.info("Web search failed",query=query,error=str(exc))
            raise