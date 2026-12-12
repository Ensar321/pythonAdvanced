from pydantic import BaseModel

class RecepieBase(BaseModel):
    name:str
    description:Optional[str]=None
    ingredients:str
    instructions:str
    cuisine:str
    difficulty:str
    category_id:Optional[int]=None

class RecepieCreate(RecepieBase):
    pass

class Recepie(RecepieBase):
    id:int
