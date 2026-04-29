from litestar import Router, get
from .models import Contact
from typing import List
from .database import contacts_db

@get("/contacts")
async def get_contacts(page: int = 1, pageSize: int = 10, sortBy: str = "id", sortDir: str = "asc") -> List[Contact]:
    # Validate sortBy
    valid_sort_fields = ["id", "name", "birthdate", "company"]
    if sortBy not in valid_sort_fields:
        sortBy = "id"
    
    # Sort the contacts
    sorted_contacts = sorted(contacts_db, key=lambda c: getattr(c, sortBy), reverse=(sortDir == "desc"))
    
    # Paginate
    start = (page - 1) * pageSize
    end = start + pageSize
    return sorted_contacts[start:end]

@get("/contacts/total")
async def total_contacts() -> dict:
    return {len(contacts_db)}


api_controller = Router(path="/api", route_handlers=[get_contacts, total_contacts])