from pydantic import BaseModel
from typing import Optional, Union,List,Dict
class analitic_config(BaseModel):
    field:Dict
    keys:List[str]

class user_auth(BaseModel):
    login:str
    password:str