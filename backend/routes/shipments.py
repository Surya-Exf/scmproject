# backend/routes/shipments.py
from fastapi import APIRouter, HTTPException, Depends
from models.shipment_model import ShipmentCreate
from database.connection import db

router = APIRouter()
router1 = APIRouter()
@router1.post("/")
async def create_shipment(sh: ShipmentCreate):
    doc = sh.dict()
    res = await db.shipments.insert_one(doc)
    return {"id": str(res.inserted_id), **doc}

@router1.get("/{tracking_id}")
async def get_shipment(tracking_id: str):
    doc = await db.shipments.find_one({"tracking_id": tracking_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Not found")
    doc["_id"] = str(doc["_id"])
    return doc
