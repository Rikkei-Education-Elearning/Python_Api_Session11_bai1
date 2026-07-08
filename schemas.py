from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse 
from typing import Any
from datetime import datetime

class parkingSlotCreate(BaseModel):
    id: int
    slot_code: str  
    zone_name: str = Field(min_length=3)
    max_weight: str = Field(gt=0)
    is_available: int

class responseModel(BaseModel):
    statusCode: int
    message : str
    error : Any | str = None
    data : Any | None = None 
    path: str
    timestamp: str

def createResponseModel(statusCode: int, message: str, error: Any | str = None, data: Any | None = None, path: str = '', timestamp: str = '') -> responseModel:
    return responseModel(
        statusCode=statusCode,
        message=message,
        error=error,
        data=data,
        path=path,
        timestamp=datetime.now().isoformat()
    )

