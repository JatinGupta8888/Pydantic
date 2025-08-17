from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='Name of Patient', description='The full name of the patient')]
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0)
    married: Optional[bool] = Field(default=None, description='Is the patient married or not?')
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]
    url: AnyUrl
    

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @model_validator(mode='after')
    def val(self):
        if self.age > 60 and 'emergency' not in self.contact_details:
            raise ValueError('older patient must have emergency contact')
        return self
    
    @computed_field
    @property
    def bmi(self):
        bmi = round(self.weight/(self.height**2),2)
        return bmi

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.bmi)
    print("Inserted")


patient_info = {
    'name': 'nitish',
    'url': 'http://linkedin.com/123',
    'email': 'abc@hdfc.com',
    'age': 70,   # make patient age > 60 to trigger validation error
    'weight': 75.4,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'email': 'abc@gmail.com', 'phone': '123','emergency':'8789'},
    'height' : 2.3
}

try:
    patient1 = Patient(**patient_info)
    insert_patient_data(patient1)
except Exception as e:
    print("Error:", e)
