from fastapi import FastAPI, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from database import get_db
from services import create_parking_slot
from schemas import parkingSlotCreate, createResponseModel, responseModel
from module import parking_slots

app = FastAPI()


def serialize_parking_slot(slot):
    return {
        'id': slot.id,
        'slot_code': slot.slot_code,
        'zone_name': slot.zone_name,
        'max_weight': slot.max_weight,
        'is_available': slot.is_available,
    }


def serialize_parking_slots(data):
    if data is None:
        return None
    if isinstance(data, list):
        return [serialize_parking_slot(item) for item in data]
    return serialize_parking_slot(data)

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return createResponseModel(
        statusCode=exc.status_code,
        message=exc.detail,
        path=request.url.path
    )

@app.get('/parking-slots', response_model=responseModel)
def get_all_parking_slots(request: Request, db: Session = Depends(get_db)):
    try:
        data = db.query(parking_slots).all()

        return createResponseModel(
            statusCode=200,
            message='tra ve thanh cong! ',
            path=request.url.path, 
            data=serialize_parking_slots(data)
        )
    except HTTPException:
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= 'Loi truy van du lieu'
        )

@app.post('/parking-slots', response_model=responseModel)
def create_parking_slot(request: Request, body: parkingSlotCreate, db: Session = Depends(get_db)):
    try: 
        create_parking_slot(body, db)
        return createResponseModel(
            statusCode=200,
            message='them cho gui xe thanh cong! ',
            path=request.url.path,
            data=body.model_dump()
        ) 
    except HTTPException:
        raise HTTPException(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= 'Loi them cho gui xe'
        )

@app.get('/parking-slots/{slot_id}', response_model=responseModel)
def get_slot_by_id( request: Request, slot_id: int, db: Session = Depends(get_db)):
    try:
        data = db.query(parking_slots).filter(parking_slots.id == slot_id).first()

        if data: 
            return createResponseModel(
                statusCode=200,
                message='tim thay cho gui xe!',
                path=request.url.path,
                data=serialize_parking_slots(data)
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Khong tim thay cho gui xe'
            )
        
    except:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= 'Loi data'
        )