from pydantic import BaseModel

class Observation(BaseModel):
    ticket_id: int
    customer_query: str

class Action(BaseModel):
    response: str