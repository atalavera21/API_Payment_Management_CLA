from pydantic import BaseModel

class ClaPagosEntity(BaseModel):
    accountNumber: str
    invoiceNumber: str
    consultTrace: str
    paymentTrace: str
    paymentDate: str
    paymentTime: str
    convertedCommission: float
    convertedTotalConceptAmount: float
    convertedDebtAmount: float
    convertedTotalAmount: float
    companyCode: str
    serviceCode: str
    agencyCode: str
    channelCode: str
    terminalCode: str