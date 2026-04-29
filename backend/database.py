from .models import Contact
from datetime import date
from typing import List
from faker import Faker

fake = Faker()

# Mock database: generate 1000 fake contacts
contacts_db: List[Contact] = [
    Contact(
        id=i + 1,
        name=fake.name(),
        birthdate=fake.date_of_birth(minimum_age=18, maximum_age=80),
        company=fake.company()
    )
    for i in range(10000)
]