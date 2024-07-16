from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from typing import List, Dict


# Clase que representa un monto con valores mínimo y máximo
class Amount(BaseModel):
    Value: Optional[float]
    MinimumValue: Optional[float]
    MaximumValue: Optional[float]
    
class AccountType(BaseModel):
    AccountTypeIdentifier: int
    
class Account(BaseModel):
    AccountType: AccountType
    
class PersonType(BaseModel):
    PersonTypeIdentifier: int
    
class PersonIdentification(BaseModel):
    PersonType: PersonType

class VariableAmount(BaseModel):
    MinimumValue: float
    MaximumValue: float

# Clase que representa un canal con una referencia de canal
class Channel(BaseModel):
    ChannelReference: int
    ChannelDescription: Optional[str]

# Clase que representa una transacción que incluye un monto y razones para la transacción
class Transaction(BaseModel):
    TransactionReasons: List[int]
    Channel : Channel

# Clase que representa un módulo de producto con una referencia de módulo
class ProductModule(BaseModel):
    ModuleReference: int

# Clase que representa un producto con un código adicional, módulo y canal
class Product(BaseModel):
    AdditionalProductCode: int
    Module: ProductModule
    Channel: Optional[Channel]

class CurrencyDetails(BaseModel):
    CurrencyInternalIdentifier: int

# Clase que representa las comisiones con varios atributos, incluyendo tipos de comisiones y montos
class Commissions(BaseModel):
    Code: int
    Type: int
    InterplazaTransactionIndicator: Optional[bool] = None
    VariableRateIndicator: Optional[bool] = None
    DailyFreeOperationCount: Optional[int] = None
    ActiveCommissionIndicator: Optional[bool] = None
    Amount: Optional[Amount]
    VariableAmount: Optional[VariableAmount]
    Transaction: Optional[Transaction]
    Product: Optional[Product]
    CurrencyDetails: Optional[CurrencyDetails]

# Clase que representa el registro de tarifas de servicio para transferencias internas
class RegisterServiceFeesInternalTransfers(BaseModel):
    Account: Account
    PersonIdentification: PersonIdentification
    Commissions: Commissions

# Clase que representa el cuerpo de la solicitud con el registro de tarifas de servicio
class RequestBody(BaseModel):
    RegisterInternalTransfers: RegisterServiceFeesInternalTransfers

# Clase principal que encapsula todo el cuerpo de la solicitud
