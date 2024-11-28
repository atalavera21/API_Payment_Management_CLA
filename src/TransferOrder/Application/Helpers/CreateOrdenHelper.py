from TransferOrder.Domain.Entity.CreateTransferOrder.BankAccountEntity import BankAccountEntity, AccountTypeEntity
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateExternalTransfers
from TransferOrder.Domain.Entity.CurrencyEntity import CurrencyEntity
from TransferOrder.Domain.Enums.ChannelEnum import ChannelEnum
from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetailsEntity import ConceptDetailsEntity, CommissionsDetails
from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetails import ConceptDetails, ConceptDetail, CommissionEntity, ChargeBearerEntity, AmmountEntity
from TransferOrder.Domain.Entity.CreditorContactInfo import CreditorContactInfo
from TransferOrder.Domain.Entity.PersonTypeEntity import PersonTypeEntity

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
    
    @staticmethod
    def validarSegundoNombreExiste(primer_nombre:Optional[str], segundo_nombre:Optional[str]) -> Optional[str]:
            if primer_nombre == "" and segundo_nombre == "":
                return "" 
            
            if segundo_nombre == "":
                return primer_nombre
            
            return f"{primer_nombre} {segundo_nombre}"
        
    @staticmethod
    def convertirModalidadACanalCLA(modalidad:str) -> Optional[str]:
            if modalidad == 2:
                return '52'
            elif modalidad == 1:
                return '90'
            else:
                raise Exception("La modalidad debe ser CCI(1) o Interoperabilidad(2)")
            
    @staticmethod
    def ConvertPersonTypeIdToString(personTypeId:int) -> Optional[str]:
        if personTypeId == 1:
            return "N"
        elif personTypeId == 2:
            return "J"
        else:
            return None
        
    @staticmethod
    def FormatCreditorMobileNumberAndCCI(transfer_modality:int, creditor_entity_code: Optional[str], creditor_contact_value: Optional[str]) -> Optional[CreditorContactInfo]:
        if transfer_modality == 2:
            numero_celular_creditor=creditor_contact_value
            numero_CCI_creditor=f"{creditor_entity_code[1:]}99999999999999999"
        elif transfer_modality == 1:
            numero_celular_creditor="999999999"
            numero_CCI_creditor=creditor_contact_value
        else:
            return None
        
        return CreditorContactInfo(
            numero_celular_creditor=numero_celular_creditor,
            numero_CCI_creditor=numero_CCI_creditor
        )
            
    @staticmethod
    def SetPersonType(person_type_value:Optional[str]) -> Optional[PersonTypeEntity]:
        if person_type_value == "N":
            tipo_persona_tipo = "NATURAL"
            tipo_persona_id = 1
        elif person_type_value == "J":
            tipo_persona_tipo = "JURIDICA"
            tipo_persona_id = 2
        else:
            return None
        
        return PersonTypeEntity(
            tipo_persona_tipo=tipo_persona_tipo,
            tipo_persona_id=tipo_persona_id
        )
        
    @staticmethod
    def SetDebtorName(debtor_id_type:int,debtor_natural_data:Optional[str],debtor_legal_data:Optional[str]) -> str:
        if debtor_id_type == 1:
            return debtor_natural_data
        elif debtor_id_type == 4:
            return debtor_legal_data
        else:
            return None
        
    @staticmethod
    def ExtractCCECommissionId(concept_details: ConceptDetailsEntity) -> Optional[str]:
        for concept in concept_details:
            key, details = concept
            if details is not None:
                detalles_conceptos: CommissionsDetails = details
                if key == 'cce_commission':
                    return detalles_conceptos.ConceptTypeIdentifier
                
        return None
    
    @staticmethod
    def ExtractCLACommissionId(concept_details: ConceptDetailsEntity) -> Optional[int]:
        for concept in concept_details:
            key, details = concept
            if details is not None:
                detalles_conceptos: CommissionsDetails = details
                if key == 'cla_commission':
                    return detalles_conceptos.ConceptTypeIdentifier
                
        return None
    
    @staticmethod
    def ExtractItfId(concept_details: ConceptDetailsEntity) -> Optional[int]:
        for concept in concept_details:
            key, details = concept
            if details is not None:
                detalles_conceptos: CommissionsDetails = details
                if key == 'itf':
                    return detalles_conceptos.ConceptTypeIdentifier
                
        return None
    
    @staticmethod
    def AcortarDireccion(direccion:str, max_length: int = 70) -> str:
        if direccion is not None and len(direccion) > max_length:
            return direccion[:max_length - 3] + "..."
        return direccion
    
    @staticmethod
    def prepare_external_fees_request_body(id_cuenta_debtor:str, debtor_account: BankAccountEntity, person_type: PersonTypeEntity, request_data: CreateExternalTransfers, channel_data: ChannelEnum, moneda_data: CurrencyEntity, creditor_agencia_apertura: str, creditor_entidad_destino: str, json_consulta_request: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "ExecuteExternalTransfers": {
                "Account": {
                    "AccountIdentification": {
                        "IdentifierValue": {
                            "Value": id_cuenta_debtor
                        }
                    },
                    "AccountType": {
                        "AccountTypeValue": debtor_account.AccountType.AccountTypeValue,
                        "AccountTypeIdentifier": debtor_account.AccountType.AccountTypeIdentifier
                    }
                },
                "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeValue": person_type.tipo_persona_tipo,
                        "PersonTypeIdentifier": person_type.tipo_persona_id
                    }
                },
                "Location": {
                    "LocationCode": None 
                },
                "Transaction": {
                    "TransactionTypeIdentifier": None, 
                    "Amount": {
                        "Value": request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value
                    },
                    "Channel": {
                        "ChannelReference": int(channel_data.value),
                        "ChannelDescription": str(channel_data.name)
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": moneda_data.CurrencyInternalIdentifier,
                        "CurrencyCodeIdentifier": moneda_data.CurrencyCodeIdentifier,
                        "CurrencyCode": moneda_data.CurrencyCode,
                        "CurrencyName": moneda_data.CurrencyName
                    }
                },
                "Product": {
                    "ProductIdentification": {
                        "Identifier": debtor_account.ProductIdentification 
                    },
                    "Channel": {
                        "ChannelReference": None,
                        "ChannelDescription": None
                    }
                },
                "CreditorAgent": {
                    "Location": {
                        "LocationCode": creditor_agencia_apertura
                    },
                    "FinancialInstitution": {
                        "Identification": f"0{creditor_entidad_destino}"
                    }
                },
                "IdentificationOrContactInformation": {
                    "Identification": json_consulta_request["identificationOrContactInformation"]
                }
            }
        }
        
    @staticmethod
    def prepare_create_transfer_request_body(request_data: CreateExternalTransfers, trace_encoded: str, json_consulta_transf_response: Any, plaza_definition: str, flag_mismo_cliente: Any, cce_channel: str, concept_details_list: List[Any], moneda_data: CurrencyEntity, concept_details: ConceptDetailsEntity, creditor_entidad_destino: Any, json_consulta_transf_request: Any, valor_comision_cce: Any, creditor_cci:Any, cla_bcr_entity_code: str) -> Dict[str, Any]:
        return {
            "CreateExternalTransfers": {
                "PartyReference": {
                    "Identification": request_data.PartyReference.Identification  
                },
                "Transaction": {
                    "MessageTypeId": "0200", 
                    "TransactionReference": trace_encoded,
                    "ReferenceTransactionId": json_consulta_transf_response["Transaction"]["InstructionIdentification"],
                    "Type": "320", 
                    "ApplicationCriteria": plaza_definition,
                    "SameCustomerFlag": flag_mismo_cliente,
                    "PurposeCode": "OTHR", 
                    "UnstructuredInformation": None,
                    "GrossSalary": {
                        "Amount": {
                            "Value": None 
                        }
                    },
                    "SalaryPaymentIndicator": None,
                    "MonthOfThePayment": None,
                    "YearOfThePayment": None
                },
                "Channel": {
                    "ChannelReference": cce_channel 
                },
                "ConceptDetails": concept_details_list,
                "Amount": {
                    "Value": str(request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value)
                },
                "CurrencyDetails": { 
                    "CurrencyInternalIdentifier": moneda_data.CurrencyInternalIdentifier,
                    "CurrencyCodeIdentifier": moneda_data.CurrencyCodeIdentifier,
                    "CurrencyCode": moneda_data.CurrencyCode,
                    "CurrencyName": moneda_data.CurrencyName
                },
                "Commission": { 
                    "Code": concept_details.cce_commission.ConceptName.replace(" ",""),
                    "Amount": {
                        "Value": str(valor_comision_cce)
                    }
                },
                "CreditorAgent": {
                    "FinancialInstitution": {
                        "Identification": f"0{creditor_entidad_destino}"
                    }
                },
                "Creditor": { 
                    "CreditCard": None,
                    "PersonName": {
                        "FullName": json_consulta_transf_response["Creditor"]["PartyIdentification"]["Name"]
                    },
                    "Location": {
                        "Address": json_consulta_transf_response["Creditor"]["Address"]["AddressLine"]
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": json_consulta_transf_request["Creditor"]["Contact"]["MobileNumber"]
                    },
                    "Account": {
                        "CCIIdentification": creditor_cci # json_consulta_transf_request["Creditor"]["Account"]["CCIIdentification"] # creditor_cci
                    }
                },
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": cla_bcr_entity_code
                    }
                },
                "Debtor": {
                    "PersonName": {
                        "FullName": json_consulta_transf_request["Debtor"]["PersonName"]["FullName"]
                    },
                    "PersonIdentification": {
                        "PersonType": json_consulta_transf_request["Debtor"]["PersonIdentification"]["PersonType"],
                        "TypeOfIdentification": json_consulta_transf_request["Debtor"]["PersonIdentification"]["TypeOfIdentification"],
                        "IdentityCardNumber": json_consulta_transf_request["Debtor"]["PersonIdentification"]["IdentityCardNumber"]
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": json_consulta_transf_request["Debtor"]["Contact"]["MobileNumber"]
                    },
                    "Location": {
                        "Address": json_consulta_transf_request["Debtor"]["Location"]["Address"] if json_consulta_transf_request["Debtor"]["Location"]["Address"] or not None else None 
                    },
                    "Account": {
                        "CCIIdentification": request_data.Debtor.Account.CCIIdentification
                    }
                }
            }
        }