from pydantic import BaseModel, Field, field_validator
import re
from datetime import datetime

class FormSubmission(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    email: str = Field(..., pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    phone: str = Field(..., description="10 digit mobile number")  # No length constraint here
    message: str = Field(..., min_length=1, max_length=500)
    
@field_validator('phone')
@classmethod
def validate_phone( phonenumber):
        # Step 1: Remove spaces from start and end
        phonenumber = phonenumber.strip()
        
        # step 2 Remove all special characters
        phonenumber = re.sub(r'[\s\-\(\)\+]', '', phonenumber)

        # Step 3: Check if only digits
        if not phonenumber.isdigit():
            raise ValueError('Phone number must contain only digits')
        
        # Step 4: Check exact length
        if len(phonenumber) != 10:
            raise ValueError('Phone number must be exactly 10 digits')
        
        # Step 5: Check first digit for Indian numbers
        if phonenumber[0] not in ['6', '7', '8', '9']:
            raise ValueError('Phone number must start with 6, 7, 8, or 9')
        
        return phonenumber