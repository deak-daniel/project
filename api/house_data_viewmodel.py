from pydantic import BaseModel

class HouseViewModel(BaseModel):
    area: int
    bedrooms: int
    bathrooms: int
    stories: int
    hasMainroad: bool
    hasGuestroom: bool
    hasBasement: bool
    hasHotwaterheating: bool
    hasAircondiontioning: bool
    parking: int
    prefarea: bool
    furnishingStatus: str