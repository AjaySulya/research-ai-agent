from langchain_core.language_models.llms import BaseLLM
from src.agents.research_agent.state import ResearchState
from src.agents.research_agent.prompts import PLANNER_PROMPT
from src.core.logger import get_logger

logger = get_logger(__name__)

NUM_QUERIS = 3

def make_planner_node(llm : BaseLLM):
    """ Generate focused search queriers for the research topic"""
    
    chain = PLANNER_PROMPT | llm

    def planner(state : ResearchState) -> dict:
        topic  = state["topic"]
        logger.info("Planning research",topic = topic)
        
        try:
            result = chain.invoke({"topic" : topic,"num_queries": NUM_QUERIS})
            raw = result.strip() if isinstance(result , str) else str(result).strip()
            
            # string he or raw me 3 queries hogi , usko queries list me store karna he tabhi store karna he jab line comment na ho
            queries = [
                line.strip()
                for line in raw.splitlines()
                if line.strip() and not line.strip().startswith("#")
            ]
            
            # fallback : if topic fails use the topic itself
            if not queries:
                queries = [topic]
                
            queries = queries[:NUM_QUERIS]
            
            logger.info("Query generated " , queries = queries)
            
            return {"search_queries": queries,"error":None}
            
        except Exception as e:
            logger.error("Planner failed Error : ",error = str(e))
            
            return {
                "search_queries": [topic],
                "error" : f"Planner error {e}",
            }
            
    return planner
