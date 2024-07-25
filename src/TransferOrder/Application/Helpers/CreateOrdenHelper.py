from typing import Optional, List, Any, Dict
from TransferOrder.Domain.Entity.CreateTransferOrder.BankAccountEntity import BankAccountEntity, AccountTypeEntity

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
                return BankAccountEntity(
                    AccountIdentification=account["AccountIdentification"],
                    AccountType=AccountTypeEntity(
                        AccountTypeValue=account["AccountType"]["AccountTypeValue"] if account["AccountType"]["AccountTypeValue"] is not None or not "" else "INDIVIDUAL",
                        AccountTypeIdentifier=account["AccountTypeIdentifier"] if account["AccountTypeIdentifier"] is not None or not "" else 1
                    ),
                    CCIIdentification=account["CCIIdentification"],
                    ProductIdentification=account["ProductIdentification"]
                )
        return None