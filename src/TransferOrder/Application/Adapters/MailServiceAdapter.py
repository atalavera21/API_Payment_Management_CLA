from pydantic import BaseModel

class MailServiceRequestAdapter(BaseModel):
    cRemitente: str
    cReceptor: str
    cMensaje: str
    cAsunto: str