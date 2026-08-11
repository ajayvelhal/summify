

class RolesPayload(BaseModel):
  role_name: str = Field(min_length=3,max_length=50)
  
