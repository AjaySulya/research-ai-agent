import os
from pathlib import Path
from src.core.settings import get_settings


def ensure_directories() -> None:
    """ Create Required directories if they don't exist. """
    settings = get_settings()
    Path(settings.cache_dir).mkdir(parents=True,exist_ok=True)
    
    
def get_cache_path(filename:str) -> str:
    settings =get_settings()
    return os.path.join(settings.cache_dir,filename)