from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class ResearchState(TypedDict):
    """ The complete ResearchState that flow through research graph. 
    Each node reads and writes to this shared state object"""
    
    topic : str # this is the user query 
    search_queries : list[str] # this is the sub query produce by the planner
    search_results : list[dict] # this is web search raw search url tooic 
     
    source_contents : list[dict] # source content from extracting
    
    source_summaries : list[dict] # top search summaries
    
    report : str # this is the final report
 
    messages : Annotated[list, add_messages] # metadata / control of the graph
    error : str | None # Error message if something went wrong