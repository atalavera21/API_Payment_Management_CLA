from typing import Optional
from pydantic import BaseModel
from datetime import datetime

# Definir modelos Pydantic 
#BIANAPI 4 CALCULAR

# Definición de la clase principal con todos los modelos

class IdentifierValue(BaseModel):
    Value: int

class AccountIdentification(BaseModel):
    IdentifierValue: IdentifierValue
    
class AccountType(BaseModel):
    AccountTypeValue: Optional[str]
    AccountTypeIdentifier: int

class Account(BaseModel):
    AccountIdentification : AccountIdentification
    AccountType: AccountType

class PersonType(BaseModel):
    PersonTypeValue: Optional[str]
    PersonTypeIdentifier: int

class PersonIdentification(BaseModel):
    PersonType: PersonType

class ProductIdentification(BaseModel):
    Identifier: int

class Product(BaseModel):
    ProductIdentification: ProductIdentification

class Amount(BaseModel):
    Value: float
    
class CurrencyDetails(BaseModel):
    CurrencyInternalIdentifier: int
    CurrencyCodeIdentifier: Optional[int]
    CurrencyCode: Optional[str]
    CurrencyName: Optional[str]

class Transaction(BaseModel):
    TransactionTypeIdentifier: int
    Amount: Amount
    CurrencyDetails: CurrencyDetails

class Location(BaseModel):
    LocationCode: int
class Channel (BaseModel):
    ChannelReference: int
class ExecuteInternalTransfers(BaseModel):
    Account: Account
    PersonIdentification : PersonIdentification
    Product: Product
    Transaction: Transaction
    Location: Location
    Channel: Channel
class CalculateCommissionIndentifierAdapter(BaseModel):
    ExecuteInternalTransfers: ExecuteInternalTransfers

    

