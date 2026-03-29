from fastapi import APIRouter

router =APIRouter()

from .schema import EventSchema


@router.get("/")
def read_events():
    # a bunch of items in a  table 
    return {"items":[1,2,3]}

@router.get("/{event_id}")
# a single row 
def get_events(event_id:int) -> EventSchema:
    return EventSchema(id=event_id)

