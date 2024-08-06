from TransferOrder.Domain.Entity.CreateTransferOrder.BankAccountEntity import BankAccountEntity, AccountTypeEntity
from TransferOrder.Domain.Entity.CurrencyEntity import CurrencyEntity
from TransferOrder.Domain.Enums.ChannelEnum import ChannelEnum
from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetailsEntity import ConceptDetailsEntity, CommissionsDetails
from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetails import ConceptDetails, ConceptDetail, CommissionEntity, ChargeBearerEntity, AmmountEntity

from typing import Optional, List, Any, Dict
import time
import hashlib
import unicodedata 

class CreateOrdenHelper:

    @staticmethod
    def ValidateDebtorCCI(cci_list: List[Dict[str, Any]], debtor_cci: str) -> bool:
        for account in cci_list:
            if account["CCIIdentification"] == debtor_cci:
                return True
        return False

    @staticmethod
    def GetAccountByCCI(cci_list: List[Dict[str, Any]], debtor_cci: str) -> Optional[BankAccountEntity]:
        for account in cci_list:
            if account["CCIIdentification"] == debtor_cci:
                account_type = account.get("AccountType", {})
                return BankAccountEntity(
                    AccountIdentification=account["AccountIdentification"],
                    AccountType=AccountTypeEntity(
                        AccountTypeValue=account_type.get("AccountTypeValue", "INDIVIDUAL"),
                        AccountTypeIdentifier=account_type.get("AccountTypeIdentifier", 1),
                    ),
                    CCIIdentification=account["CCIIdentification"],
                    ProductIdentification=account["ProductIdentification"]
                )
        return None

    @staticmethod
    def GetCurrencyDetailsById(idCurrency:int) -> Optional[CurrencyEntity]:
        if idCurrency == 1:
            return CurrencyEntity(
                CurrencyInternalIdentifier="1",
                CurrencyCodeIdentifier="604",
                CurrencyCode="PEN",
                CurrencyName="SOLES"
            )
        elif idCurrency == 2:
            return CurrencyEntity(
                CurrencyInternalIdentifier="2",
                CurrencyCodeIdentifier="840",
                CurrencyCode="USD",
                CurrencyName="DÓLARES"
            )
        else:
            return None

    @staticmethod
    def GetChannelNameById(idChannel: str) -> Optional[ChannelEnum]:
        if idChannel == "1":
            return ChannelEnum(1)
        elif idChannel == "11":
            return ChannelEnum(11)
        else:
            return False

    @staticmethod
    def GetCreditorEntityCommissions(commissions: List) -> ConceptDetailsEntity:
        concept_details = ConceptDetailsEntity()
        for commission in commissions:
            if commission["ConceptDescription"] == "ITF":
                concept_details.itf = CommissionsDetails(**commission)
            elif commission["ConceptDescription"] == "COMISIÓN POR TRANSFERENCIA CCE LOS ANDES":
                concept_details.cla_commission = CommissionsDetails(**commission)
            elif commission["ConceptDescription"] == "COMISIÓN POR TRANSFERENCIA CCE BANCO DESTINO":
                concept_details.cce_commission = CommissionsDetails(**commission)
        return concept_details

    @staticmethod
    def ConvertNameToCode(commission_details: CommissionsDetails) -> Optional[str]:
        if commission_details.TransactionScopeTypeName == "INTERPLAZA":
            return "O"
        elif commission_details.TransactionScopeTypeName == "PLAZA":
            return "M"
        elif commission_details.TransactionScopeTypeName == "EXCLUSIVA":
            return "E"

    @staticmethod
    def PopulateCommissionEntity(commissions_concepts: ConceptDetailsEntity, itf_commission:Optional[float], cce_commission:Optional[float], cla_commission: Optional[float]) -> List[any]:
        lista_conceptos = []
        for concept in commissions_concepts:
            key, details = concept
            if details is not None:
                detalles_conceptos: CommissionsDetails = details
                nuevo_concepto = {
                    "ConceptTypeIdentifier": int(detalles_conceptos.ConceptTypeIdentifier),
                    "Commission": {
                        "Amount": {
                            "Value": (
                                itf_commission if key == 'itf' else 
                                cce_commission if key == 'cce_commission' else 
                                cla_commission
                            )
                        }
                    },
                    "ChargeBearer": {
                        "BorneByDebtorAgent": detalles_conceptos.ChargeBearer.BorneByDebtorAgent
                    }
                }
                lista_conceptos.append(nuevo_concepto)

        return lista_conceptos

    @staticmethod
    def ConvertIdChannelToCCE(channel:str) -> str:
        if channel == '11':
            return '52'
        else:
            return '90'
        
    @staticmethod
    def ConvertModalityToCCEChannel(modality:int) -> Optional[str]:
        if modality == 1:
            return '90'
        elif modality == 2:
            return '52'
        else:
            return None
        
    @staticmethod
    def ConvertToNumericStringTrace(string_trace:str) -> str:
        num = int(string_trace, 16)
        timestamp = int(time.time() * 1000)
        combined = str(num) + str(timestamp)
        unique_numeric_string = combined[:25]
        
        return unique_numeric_string
    
    @staticmethod
    def RemoveAccents(input_str:str) -> Optional[str]:
        if input_str is None:
            return None
        nfkd_form = unicodedata.normalize('NFKD', input_str)
        return ''.join([c for c in nfkd_form if not unicodedata.combining(c)])