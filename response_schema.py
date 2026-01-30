from pydantic import BaseModel
from typing import List

class CodeReviewResponse(BaseModel):
    summary: str
    potential_bugs: List[str]
    improvement_suggestions: List[str]
    security_considerations: List[str]
    code_readbility: List[str]
