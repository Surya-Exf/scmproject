
from pydantic import BaseModel, Field
from typing import Optional

class ShipmentCreate(BaseModel):
    tracking_id: str
    origin: str
    destination: str
    status: Optional[str] = "created"

class ShipmentDB(ShipmentCreate):
    id: str = Field(..., alias="_id")
