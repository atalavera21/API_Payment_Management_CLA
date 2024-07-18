from typing import Optional
from pydantic import BaseModel
from datetime import datetime

# Definir modelos Pydantic 
#BIANAPI 4 CALCULAR

# Definición de la clase principal con todos los modelos
class ServiceFeesInternalTransfersModels(BaseModel):
    
    class IdentifierValue(BaseModel):
        Value: int
    
    class AccountIdentification(BaseModel):
        IdentifierValue: 'ServiceFeesInternalTransfersModels.IdentifierValue'
        
    class AccountType(BaseModel):
        AccountTypeValue: Optional[str]
        AccountTypeIdentifier: int
    
    class Account(BaseModel):
        AccountIdentification : 'ServiceFeesInternalTransfersModels.AccountIdentification'
        AccountType: 'ServiceFeesInternalTransfersModels.AccountType'
 
    class PersonType(BaseModel):
        PersonTypeValue: Optional[str]
        PersonTypeIdentifier: int
    
    class PersonIdentification(BaseModel):
        PersonType: 'ServiceFeesInternalTransfersModels.PersonType'
 
    class ProductIdentification(BaseModel):
        Identifier: int
 
    class Product(BaseModel):
        ProductIdentification: 'ServiceFeesInternalTransfersModels.ProductIdentification'
 
    class Amount(BaseModel):
        Value: float
 
    class Transaction(BaseModel):
        TransactionTypeIdentifier: int
        Amount: 'ServiceFeesInternalTransfersModels.Amount'
        CurrencyDetails: 'ServiceFeesInternalTransfersModels.CurrencyDetails'

    class CurrencyDetails(BaseModel):
        CurrencyInternalIdentifier: int
        CurrencyCodeIdentifier: Optional[int]
        CurrencyCode: Optional[str]
        CurrencyName: Optional[str]
 
    class Location(BaseModel):
        LocationCode: int
    class Channel (BaseModel):
        ChannelReference: int
    class ExecuteInternalTransfers(BaseModel):
        Account: 'ServiceFeesInternalTransfersModels.Account'
        PersonIdentification : 'ServiceFeesInternalTransfersModels.PersonIdentification'
        Product: 'ServiceFeesInternalTransfersModels.Product'
        Transaction: 'ServiceFeesInternalTransfersModels.Transaction'
        Location: 'ServiceFeesInternalTransfersModels.Location'
        Channel: 'ServiceFeesInternalTransfersModels.Channel'
    class CalculateCommissionIndentifierAdapter(BaseModel):
        ExecuteInternalTransfers: 'ServiceFeesInternalTransfersModels.ExecuteInternalTransfers'

    

