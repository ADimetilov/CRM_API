from pydantic import BaseModel
from typing import Optional, Union,List,Dict
class analitic_config(BaseModel):
    field:Dict = None
    keys:List[str]