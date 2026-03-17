from dataclasses import dataclass ,field
import httpx
from bs4 import BeautifulSoup
from tenacity import retry,stop_after_attempt,wait_exponential
from src.core.logger import get_logger

logger = get_logger(__name__)

HEADERS = {
    "User-Agent" : (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

TIMEOUT = 15.0
MAX_CONTENT_CHAR = 8000

@dataclass
class ExtractedPage:
    """ This is a dataclass which store the data which are use for extracting page."""
    url:str 
    title:str
    content:str
    error:str | None = None
    metadata : dict = field(default_factory=dict)
    
    
    @property
    def success(self) -> bool:
        return self.error is None and bool(self.content)
    
class WebPageReader:
    def __init__(self):
        self.client = httpx.Client(
            headers=HEADERS,
            timeout=TIMEOUT,
            follow_redirects=True,
        )
        
    @retry(
        stop = stop_after_attempt(2),
        wait=wait_exponential(multiplier=1,min=1,max=5),
    )
    def read(self,url:str) -> ExtractedPage:
        """ Fetch and Extract main text content from URL"""
        
        logger.info("Reading WebPage",url=url)
        
        try:
            response = self.client(url)
            response.raise_for_status()
            
            
            soup = BeautifulSoup(response.text,"lxml")
            
            # Remove noise elements
            for tag in soup(["script", "style", "nav", "footer",
                              "header", "aside", "form", "iframe"
            ])  :
                tag.decompose()
                
            
            title = soup.title.string.strip() if soup.title else ""
            
                         # Prefer article/main content containers
            content_el = (
                soup.find("article")
                or soup.find("main")
                or soup.find(id="content")
                or soup.find(class_="content")
                or soup.body
            )  
            
            if not content_el:
                return ExtractedPage(
                    url=url,
                    title=title,content="",
                    error="No content element Found"
                )   
                
            paragraphs = content_el.find_all("p")
            
            text = "\n\n".join(p.get_text(separator=" ", strip=True)
                               for p in paragraphs if len(p.get_text(strip=True)) > 40)

            # trim or limit
            text  = text[:MAX_CONTENT_CHAR]
            logger.info("Page Read Successfully",url=url,chars = len(text))
            
            return ExtractedPage(url=url,title=title,content=text)
    
    
    
        except httpx.HTTPStatusError as e:
            msg = f"HTTP {e.response.status_code}"
            logger.warning("Page fetch Error",url=url,error = msg)
            return ExtractedPage(url=url,title="",content="",error=msg)
        
        except Exception as e:
            logger.warning("Page read error", url=url, error=str(e))
            return ExtractedPage(url=url, title="", content="", error=str(e))
    
    
    def read_many(self,urls:list[str]) -> list[ExtractedPage]:
                """ Read multiple URLs, skipping failures gracefully"""
                
                results = []
                
                for url in urls:
                    page = self.read(url)
                    results.append(page)
                return results
            
    def __del__(self):
        try:
            self.client.close()
        except Exception:
            pass