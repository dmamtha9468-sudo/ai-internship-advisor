from pydantic import BaseModel
from typing import List, Optional

# What AI sees
class Observation(BaseModel):
    available_jobs: List[str]
    user_skills: List[str]
    message: str

# What AI does
class Action(BaseModel):
    action_type: str
    job_index: Optional[int] = None

# Reward system
class Reward(BaseModel):
    score: float
    feedback: str