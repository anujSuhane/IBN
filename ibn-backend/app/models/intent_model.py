from pydantic import BaseModel, Field, validator
from typing import List, Literal

# Define allowed value types for characteristics
ALLOWED_VALUE_TYPES = ['ms', 'Mbps']

class Characteristic(BaseModel):
    name: str
    value: float
    valueType: Literal['ms', 'Mbps']

    @validator('value')
    def validate_value_positive(cls, v):
        if v <= 0:
            raise ValueError("Value must be greater than 0.")
        return v

class Intent(BaseModel):
    name: str = Field(..., min_length=3, description="Name of the intent")
    intentType: str = Field(..., description="Type of intent like Private5GSlice")
    enterpriseId: str = Field(..., description="Enterprise requesting the intent")
    characteristic: List[Characteristic]

    @validator('characteristic')
    def check_required_characteristics(cls, char_list):
        required = {"latencyTarget", "bandwidth"}
        found = {c.name for c in char_list}
        missing = required - found
        if missing:
            raise ValueError(f"Missing required characteristic(s): {', '.join(missing)}")
        return char_list
