from pydantic import BaseModel, ConfigDict

class DocumentBase(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)