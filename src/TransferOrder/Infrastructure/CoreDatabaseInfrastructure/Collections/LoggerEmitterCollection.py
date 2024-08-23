from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class LoggerEmitterCollection(BaseModel):
    _id: str | None = None
    dDateRequest: Optional[datetime]
    cJsonRequest: Optional[str]
    cCreditorParticipantCode: Optional[str]
    dDateRequestApiExt: Optional[datetime]
    cJsonResponseApi: Optional[str]
    idKardexOperacion: Optional[str]
    responseCode: Optional[str]
    nMontoOperacion: Optional[float]
    EstadoOperacion: Optional[str]
    channelIdentification: Optional[str]
    operationStatus: Optional[str]
    creditosParticipantCode: Optional[str]
    cProxyType: Optional[str]
    cProxyValue: Optional[str]
    dDateResponse: Optional[datetime]
    cDebtorId: Optional[str]
    cParentId: Optional[str]
    reasonCode: Optional[str]
    messageIdentification: Optional[str]
    cJsonRequestApiExt: Optional[str]
    dFechaHoraResponse: Optional[datetime]
    cOperationType: Optional[str]
    lResponse: Optional[str]
    dDateResponseApiExt: Optional[datetime]
    cJsonResponseApiExt: Optional[str]
    instructionId: Optional[str]
    cCreditorCCI: Optional[str]
    cJsonResponse: Optional[str]