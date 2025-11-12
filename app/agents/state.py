from pydantic import BaseModel
from typing import Optional


class State(BaseModel):
    question: str
    plan: Optional[str] = None
    text: Optional[str] = None
