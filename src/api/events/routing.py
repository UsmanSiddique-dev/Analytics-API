from fastapi import APIRouter, Request
from .models import EventModel,EventCreateSchema,EventListSchema,EventUpdateSchema
router=APIRouter()
from src.api.db.config import DATABSE_URL

#  /api/events
@router.get("/")
def read_events() -> EventListSchema :
   return {
       "items":[{
           id:"4"
       },
                {
           id:"3"
       },
                {
           id:"1"
       },
                ],
       "count":3
   }


@router.get("/{eventId}")
def read_event(eventId) -> EventModel:
    return {
        'id':eventId
    }

@router.post("/")
def create_event(payload:EventCreateSchema ) -> EventModel:
    data=payload.model_dump()
    
    return {
        "id":123,
        **data
        
    }


@router.put("/{event_id}")
def update_event(event_id:int, payload: EventUpdateSchema ) -> EventModel:
    print(type(payload))

    return {
        "id":event_id
    }
@router.delete("/{event_id}")
def delete_event(event_id:int,request:Request ) -> EventModel:
    
    return {
        "id":event_id
    }


    




