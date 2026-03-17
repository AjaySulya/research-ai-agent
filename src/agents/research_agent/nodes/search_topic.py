from src.agents.research_agent.state import ResearchState
from src.tools.search.web_search import WebSearchTool
from src.core.logger import get_logger


logger  = get_logger(__name__)

def make_search_topic_node(search_tool : WebSearchTool):
    """ Execute all planed queries and aggregate results"""
    
    def search_topic(state : ResearchState):
        queries = state.get("search_queries",[])
        
        if not queries:
            logger.warning("No search query provided")
            return {"search results": [],"error": "No search query to execute"}
        
        
        seen_urls : set[str] = set() # i use set data structure because of i have to search is url present there or not 
        all_results : list[dict] = [] 
        
        for query in queries:
            try:
                results = search_tool.search(query)
                
                for r in results:
                    if r.url not in seen_urls:
                        seen_urls.add(r.url)
                        all_results({
                            "title" : r.title,
                            "url" : r.url,
                            "snippet" : r.snippet,
                            "score" : r.score,
                            "query" : r.query,
                        })
                
            except Exception as e:
                logger.error("search query failed ",query = query,error = str(e))

        logger.info("Search face complete ", total_results = len(all_results))
        
        return {"search_results":all_results,"error": None}
    
    return search_topic                        
                        