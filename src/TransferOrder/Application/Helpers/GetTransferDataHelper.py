from typing import Any, Dict

from TransferOrder.Domain.Entity.CreditorContactInfo import CreditorContactInfo
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity


class GetTransferDataHelper:
    
    @staticmethod
    def ReplaceEmptyStringsWithNulls(data):
        for key, value in data.items():
            if value == "":
                data[key] = None
        return data
    
    @staticmethod
    def prepare_payment_initiation_retrieve_request_data(cla_bcr_entity_code: str, debtor_full_nombre: str, tipo_persona: str, request_data: GetDataTransferEntity, debtor_address_formatted: str, mobile_cci:CreditorContactInfo, canal_operacion: str) -> Dict[str, Any]:
        return {
            "RetrieveExternalTransfers": {
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": cla_bcr_entity_code
                    }
                },
                "Debtor": {
                    "PersonName": {
                        "FullName": f"{debtor_full_nombre if debtor_full_nombre != None else None}"
                    },
                    "PersonIdentification": {
                        "PersonType": f"{tipo_persona if tipo_persona != None else None}",
                        "TypeOfIdentification": f"{request_data.typeOfIdentification if request_data.typeOfIdentification != None else None}",
                        "IdentityCardNumber": f"{request_data.identityCardNumber if request_data.identityCardNumber != None else None}"
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": None
                    },
                    "Location": {
                        "Address": f"{debtor_address_formatted if debtor_address_formatted is not None else None}"
                    }
                },
                "CreditorAgent": {
                    "FinancialInstitution": {
                        "Identification": f"{request_data.financialInstitutionIdentification if request_data.financialInstitutionIdentification != None else None}"
                    }
                },
                "Creditor": {
                    "CreditCard": None,
                    "Location": {
                        "Address": None
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": f"{mobile_cci.numero_celular_creditor if mobile_cci.numero_celular_creditor != None else None}"
                    },
                    "Account": {
                        "CCIIdentification": f"{mobile_cci.numero_CCI_creditor if mobile_cci.numero_CCI_creditor != None else None}"
                    }
                },
                "Transaction": {
                    "Type": "320",
                    "ProxyValue": None,
                    "ProxyType": None,
                    "Channel": {
                        "ChannelReference": f"{canal_operacion if canal_operacion != None else None}"
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": f"{request_data.currencyInternalIdentifier if request_data.currencyInternalIdentifier != None else None}"
                    }
                }
            }
        }