from sqlalchemy.orm import Session
from module import parking_slots, Base
from schemas import parkingSlotCreate
from database import engine

Base.metadata.create_all(bind=engine)

def create_parking_slot(parking_slot: parkingSlotCreate, db: Session):
    new_parking_slot = parking_slots(
        id = parking_slot.id,
        slot_code = parking_slot.slot_code,
        zone_name = parking_slot.zone_name,
        max_weight = parking_slot.max_weight,
        is_available = parking_slot.is_available
    )

    db.add(new_parking_slot)
    db.commit()
    db.refresh(new_parking_slot)

    return new_parking_slot

