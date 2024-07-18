from pydantic import BaseModel

class Account(BaseModel):
    CCIIdentification: str

class Debtor(BaseModel):
    Account: Account

class Amount(BaseModel):
    Value: float

class Commission(BaseModel):
    Amount: Amount

class Transaction(BaseModel):
    Amount: Amount
    Commission: Commission

class MoneyTransferInstruction(BaseModel):
    MoneyTransferInstructionAmount: Amount

class CreateExternalTransfers(BaseModel):
    Debtor: Debtor
    Transaction: Transaction
    MoneyTransferInstruction: MoneyTransferInstruction
    CurrencyInternalIdentifier: int

class CreateTransferOrderRequest(BaseModel):
    CreateTransferOrderRequest: CreateExternalTransfers