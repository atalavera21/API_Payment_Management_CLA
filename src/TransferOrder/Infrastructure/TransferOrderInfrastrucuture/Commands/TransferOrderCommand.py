from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication as IMainLoggerApplication

from TransferOrder.Application.Helpers.GetTransferDataHelper import GetTransferDataHelper
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity, EvaluateContactSweepResponse, ContactListItem, Contact, BankingServiceDetail, CreditorAgent as CreditorAgentContactSweep, FinancialInstitution as FinancialInstitutionContactSweep
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity, RetrieveExternalTransfersResponse, Creditor, CreditorAgent, Debtor, PartyIdentification, Account, PhoneAddress, BankOperation, Location, FinancialInstitution, PersonName, BankAccount, AccountType as AccountTypeConsulta
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity 

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import CreateTransferOrderResponse, CreateExternalTransfersResponse, Balance, MoneyTransferInstruction, MoneyTransferTransaction, MoneyTransferInstructionAmount,Commission,CommissionAmount,MoneyTransferTransactionAmount

from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication

from TransferOrder.Domain.Enums.ModalidadConsultaCCIEnum import ModalidadConsultaCCIEnum
from TransferOrder.Application.Helpers.CreateOrdenHelper import CreateOrdenHelper

from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetailsEntity import ConceptDetailsEntity

from datetime import datetime
from typing import Optional
from decimal import Decimal

import json
import os
import logging

class TransferOrderCommand (ITransferOrderInfrastructure):
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.__mongo_command: ILoggerApplication = get_dependency(ILoggerApplication)
        self.__mongo_main_logger: IMainLoggerApplication = get_dependency(IMainLoggerApplication)
        self.logger = logging.getLogger(__name__)
        self.__base_uri_consulta = os.environ.get("URI_BASE", "").rstrip('/')
        self.__base_uri_transf = os.environ.get("URI_BASE_TRANSF", "").rstrip('/')
        self.__common_helper = CreateOrdenHelper()
        self.__get_transfer_data_helper = GetTransferDataHelper()
        
    logging.basicConfig(level=logging.INFO)
    
    async def contact_sweep_evaluate(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request:Optional[ContactSweepRequestEntity]) -> ContactSweepResponseEntity:
        
        datos_vacios = request.validate_empty_fields()
        
        if channelIdentification is None:
            datos_vacios.append("channelIdentification")
        
        if messageIdentification is None:
            datos_vacios.append("messageIdentification")
        
        if datos_vacios:
            return ContactSweepResponseEntity(
                EvaluateContactSweepResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Los siguientes campos no pueden ir vacíos: {datos_vacios}"
                )]
            )
        
        consulta_base_uri = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')
        consulta_barrido_uri = os.environ.get("URI_TRANSF_CONSULTA_EVALUATE", "").strip('/')
        full_uri = f"{self.__base_uri_transf}/{consulta_base_uri}/{consulta_barrido_uri}" 
        
        self.__builder_api_client.http(full_uri)
        
        self.__builder_api_client.headers({
            "channelIdentification": channelIdentification,
            "messageIdentification": messageIdentification
        })
        
        request_body = {
            "EvaluateContactSweep": {
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": request.RetrieveContactSweep.DebtorAgent.FinancialInstitution.Identification
                    }
                },
                "MessageIdentification": {
                    "CCEHash": request.RetrieveContactSweep.MessageIdentification.CCEHash
                },
                "Contact": {
                    "CustomerPhoneNumber": request.RetrieveContactSweep.Contact.CustomerPhoneNumber
                },
                "ContactList": request.RetrieveContactSweep.ContactList
            }
        }
        
        try:
            
            result: HttpResponseEntity = await self.__builder_api_client.post(request_body)
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar el servidor :: {str(ex)}"
                )]
            )
        
        if "errors" in result.Content:
            error_list = result.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]            
            return ContactSweepResponseEntity(EvaluateContactSweepResponse=None,errors=field_error_entities)
        
        data = result.Content["EvaluateContactSweepAdapter"]
        
        contact_list_items = []
        for contact in data['contactList']:
            banking_service_details = [
                BankingServiceDetail(
                    DirectoryCode=result['directoryCode'],
                    CreditorAgent=CreditorAgentContactSweep(
                        FinancialInstitution=FinancialInstitutionContactSweep(
                            Identification=result['entityCode']
                        )
                    )
                ) for result in contact['results']
            ]
            contact_list_item = ContactListItem(
                Contact=Contact(
                    PhoneNumber=contact['contactNumber']
                ),
                BankingServiceDetails=banking_service_details
            )
            contact_list_items.append(contact_list_item)

        data_response = EvaluateContactSweepResponse(
            ReasonCode=data['reasonCode'],
            ResponseCode=data['responseCode'],
            ContactList=contact_list_items
        )
        
        return ContactSweepResponseEntity(
            EvaluateContactSweepResponse = data_response,
            errors=None
        )
        
    async def get_transfer_order_data(self, request_data:GetDataTransferEntity) -> GetOrderDataResponseEntity:
        
        datos_vacios = request_data.validate_empty_fields()
        
        if datos_vacios:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Los siguientes campos no pueden ir vacíos: {datos_vacios}"
                )]
            )
        
        consulta_cliente_uri = os.environ.get("URI_CONSULTA_CLIENTE", "").strip('/')
        consulta_cliente_full_uri = f"{self.__base_uri_consulta}/{consulta_cliente_uri}"

        try:
            consulta_cliente_data: HttpResponseEntity = await self.__builder_api_client.http(consulta_cliente_full_uri
                                                            ).params({
                                                                "idTipoDocumento": request_data.typeOfIdentification,
                                                                "cDocumento": request_data.identityCardNumber,
                                                                "idUsuario": 0,
                                                                "idSectorEconomico": 0,
                                                                "isNotCalledByCplx": True
                                                            }).get()
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar los datos del cliente :: {str(ex)}"
                )]
            )

        # ========================================================
        # IMPRIME DATOS PARA MOTIVOS DE PRUEBAS - RETIRAR CUANDO PASE A QA
        # ========================================================
       
        # print("------------------------------------------")
        # print(f"""
        # consulta response:
        # {str(consulta_cliente_data.Content).replace("None","null")}
        # """)
        # print("------------------------------------------")

        if isinstance(consulta_cliente_data.Content.get("data"), dict) and not consulta_cliente_data.Content["data"]:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Datos del cliente no encontrados"
                )]
            )

        consulta_cliente_formatted = self.__get_transfer_data_helper.ReplaceEmptyStringsWithNulls(consulta_cliente_data.Content.get('data'))
        
        canal_operacion = self.__common_helper.convertirModalidadACanalCLA(request_data.identificationOrContactInformation)
        
        datos_debtor = consulta_cliente_formatted
        
        contexto_transf = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')

        tipo_persona = self.__common_helper.ConvertPersonTypeIdToString(request_data.personTypeIdentifier)
        
        if tipo_persona == None:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Ingrese un tipo de persona válido"
                )]
            )
        
        mobile_cci = self.__common_helper.FormatCreditorMobileNumberAndCCI(request_data.identificationOrContactInformation,request_data.financialInstitutionIdentification,request_data.identificationOrContactValue)

        if mobile_cci == None:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Ingrese un tipo de modalidad válido"
                )]
            )

        debtor_natural_full_name = f"{datos_debtor.get('cApellPaterno','')} {datos_debtor.get('cApellMaterno','')} {self.__common_helper.validarSegundoNombreExiste(datos_debtor.get('cPrimerNombre',''), datos_debtor.get('cSegundoNombre',''))}"
        debtor_legal_full_name = f"{datos_debtor.get('cNombreRepresentante','')}"
        debtor_address = self.__common_helper.RemoveAccents(datos_debtor.get('cDireccionDomicilio', ''))
        debtor_nombre = self.__common_helper.SetDebtorName(request_data.typeOfIdentification,debtor_natural_full_name,debtor_legal_full_name)
        debtor_full_nombre = debtor_nombre.replace("None","").strip()
        
        debtor_address_formatted = self.__common_helper.AcortarDireccion(debtor_address) 
        if debtor_full_nombre == None:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Tipo de documento no válido"
                )]
            )
        serviceRequest = {
            "RetrieveExternalTransfers": {
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": "0849"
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
                        "MobileNumber": f"{datos_debtor.get('cTelefono') if datos_debtor.get('cTelefono') != None else '999999999'}"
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

        consulta_endpoint = os.environ.get("URI_TRANSF_CONSULTA_RETRIEVE", "").strip('/')
        consulta_transf_full_uri = f"{self.__base_uri_transf}/{contexto_transf}/{consulta_endpoint}"
        
        try:
            headers = {}
            if request_data.channelIdentification is not None:
                headers["channelIdentification"] = request_data.channelIdentification
            if request_data.messageIdentification is not None:
                headers["messageIdentification"] = request_data.cceTrace
        
            consulta_transf_data: HttpResponseEntity = await self.__builder_api_client.http(consulta_transf_full_uri
                                                                                    ).headers(headers
                                                                                    ).post(body=serviceRequest)
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar servicio de consulta recurso transferencia :: {str(ex)}"
                )]
            )
        
        # ========================================================
        # IMPRIME DATOS PARA MOTIVOS DE PRUEBAS - RETIRAR CUANDO PASE A QA
        # ========================================================
       
        # print("------------------------------------------")
        # print(f"""
        # consulta request:
        # {str(serviceRequest).replace("None","null")}
        # """)
        # print(f"""
        # consulta response:
        # {str(consulta_transf_data.Content).replace("None","null")}
        # """)
        # print("------------------------------------------")
        
        if 'errors' in consulta_transf_data.Content:
            error_list = consulta_transf_data.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]            
            return GetOrderDataResponseEntity(RetrieveExternalTransfersResponse=None,errors=field_error_entities)

        consulta_response = consulta_transf_data.Content["RetrieveExternalTransfersResponse"]
        agencia_creditor = consulta_response["Creditor"]["Account"]["CCIIdentification"][3:6] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
        codigo_entidad_destino = consulta_response["Creditor"]["Account"]["CCIIdentification"][:3]
        
        creditor = Creditor(
            PartyIdentification=PartyIdentification(
                IdentificationNumber=str(consulta_response["Creditor"]["PartyIdentification"]["Identification"]) if consulta_response["Creditor"]["PartyIdentification"]["Identification"] is not None else "99999999",
                Name=consulta_response["Creditor"]["PartyIdentification"]["Name"] if consulta_response["Creditor"]["PartyIdentification"]["Name"] is not None else None 
            ),
            Account=Account(
                CCIIdentification=consulta_response["Creditor"]["Account"]["CCIIdentification"] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
            ),
            PhoneAddress=PhoneAddress(
                MobileNumber=consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] if consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] is None else None
            ),
            BankOperation=BankOperation(
                CustomerIndicator= True if consulta_response["Transaction"]["SameCustomerFlag"] == 'M' else False
            )
        )
        
        creditor_agent = CreditorAgent(
            Location=Location(
                LocationCode=agencia_creditor if agencia_creditor is not None else None
            ),
            FinancialInstitution=FinancialInstitution(
                Identification=codigo_entidad_destino
            )
        )

        debtor = Debtor(
            PersonName=PersonName(
                FullName=debtor_full_nombre
            ),
            BankAccounts=[
                BankAccount(
                    AccountIdentification=str(item["AccountIdentification"]),
                    AccountType=AccountTypeConsulta(
                        AccountTypeValue=item["AccountType"]["AccountTypeValue"],
                        AccountTypeIdentifier=item["AccountType"]["AccountTypeIdentifier"]
                    ),
                    CCIIdentification=str(item["CCIIdentification"]),
                    ProductIdentification=int(item["ProductIdentification"])
                ) for item in consulta_response["Debtor"]["BankAccounts"]
            ]
        )
        
        return GetOrderDataResponseEntity(
            RetrieveExternalTransfersResponse=RetrieveExternalTransfersResponse(
                InstructionIdentification=consulta_response["Transaction"]["InstructionIdentification"],
                Creditor=creditor,
                CreditorAgent=creditor_agent,
                Debtor=debtor
            ),
            errors=None
        )

    async def create_transfer_order(self, channelIdentification:Optional[str] = None, messageIdentification: Optional[str] = None, request:Optional[CreateTransferOrderRequest] = None) -> CreateTransferOrderResponse:

        datos_vacios = request.validate_empty_fields()
        
        if datos_vacios:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Los siguientes campos no pueden ir vacíos:  {datos_vacios}"
                )]
            )
        
        request_data = request.CreateExternalTransfers
        
        try:
            consulta_request_data = await self.__mongo_main_logger.get_log_by_instructionId(str(messageIdentification))
            
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar trace de operacion consulta :: {str(ex)}"
                )]
            )
        
        if consulta_request_data == None:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"No se encontro una consulta previa valida"
                )]
            )
        
        json_consulta_request = json.loads(consulta_request_data.get('cJsonRequest'))
        
        try:
            consulta_transf_data = await self.__mongo_command.get_log(messageIdentification)
            
            consulta_transf_to_json_request = json.loads(consulta_transf_data.cJsonRequest)
            json_consulta_transf_request = consulta_transf_to_json_request.get('RetrieveExternalTransfers')
            
            consulta_transf_to_json_response = json.loads(consulta_transf_data.cJsonResponse)
            json_consulta_transf_response = consulta_transf_to_json_response.get('RetrieveExternalTransfersResponse')
            
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar datos de consulta de transferencia :: {str(ex)}"
                )]
            )
        
        if not self.__common_helper.ValidateDebtorCCI(json_consulta_transf_response.get('Debtor',{}).get('BankAccounts',''), request_data.Debtor.Account.CCIIdentification):
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Numero de CCI no corresponde al deudor"
                )]
            )
        
        if consulta_transf_to_json_request.get("Transaction", {}).get("Channel", {}).get("ChannelReference", "") == "52" and consulta_transf_to_json_request.get("Transaction", {}).get("CurrencyDetails", {}).get("CurrencyInternalIdentifier", "") == "2":
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"La modalidad Interoperabilidad no admite la moneda dólar"
                )]
            )
        
        debtor_account = self.__common_helper.GetAccountByCCI(json_consulta_transf_response.get('Debtor',{}).get('BankAccounts',''), request_data.Debtor.Account.CCIIdentification)
        
        uri_comisiones_cce_contexto = os.environ.get("URI_COMISIONES_CCE", "").strip('/')
        uri_comisiones_calculo = os.environ.get("URI_COMISIONES_CCE_CALCULAR", "").strip('/')
        
        id_cuenta_debtor = debtor_account.CCIIdentification[6:-2].lstrip('0')
        
        creditor_cci = json_consulta_transf_response["Creditor"]["Account"]["CCIIdentification"]
        creditor_entidad_destino = creditor_cci[:3]
        creditor_agencia_apertura = creditor_cci[3:6]
        
        person_type = self.__common_helper.SetPersonType(consulta_transf_to_json_request["RetrieveExternalTransfers"]["Debtor"]["PersonIdentification"]["PersonType"])
        
        if person_type is None:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Debe enviar un tipo de persona válido"
                )]
            )

        channel_data = self.__common_helper.GetChannelNameById(channelIdentification)
        
        cce_channel = self.__common_helper.ConvertModalityToCCEChannel(json_consulta_request["identificationOrContactInformation"])
        
        if cce_channel == None:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Modalidad no permitida"
                )]
            )
        
        moneda_data = self.__common_helper.GetCurrencyDetailsById(request_data.CurrencyInternalIdentifier)
        
        if moneda_data is None:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Identificador de moneda fuera de rango"
                )]
            )
        
        comision_request = {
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

        try:
            full_uri_comision = f"{self.__base_uri_transf}/{uri_comisiones_cce_contexto}/{uri_comisiones_calculo}"
            comision_data: HttpResponseEntity = await self.__builder_api_client.http(full_uri_comision
                                                                               ).headers({
                                                                                   "channelIdentification": channelIdentification,
                                                                                   "messageIdentification": messageIdentification
                                                                               }).post(body=comision_request)
            
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar datos de comisiones :: {str(ex)}"
                )]
            )
       
        #========================================================
        # IMPRIME DATOS PARA MOTIVOS DE PRUEBAS - RETIRAR CUANDO PASE A QA
        #========================================================
       
        # print("------------------------------------------")
        # print(f"""
        # Comision request:
        # {str(comision_request).replace("None","null")}
        # """)
        # print(f"""
        # Comision response:
        # {str(comision_data.Content).replace("None","null")}
        # """)
        # print("------------------------------------------")
       
        if "errors" in comision_data.Content:
            error_list = comision_data.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]            
            return CreateTransferOrderResponse(CreateExternalTransfersResponse=None,errors=field_error_entities)

        concept_details:ConceptDetailsEntity = self.__common_helper.GetCreditorEntityCommissions(comision_data.Content["ExecuteExternalTransfersResponse"]["ConceptDetails"])
        if concept_details.cce_commission == None:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Tarifa de CCE no encontrada"
                )]
            )
        
        plaza_definition = self.__common_helper.ConvertNameToCode(concept_details.cce_commission)
        concept_details.model_dump(exclude_none=True)
        flag_mismo_cliente = json_consulta_transf_response["Transaction"]["SameCustomerFlag"]
        accrued_fee_amount = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["AccruedFeeAmount"]),2)
        cce_commission_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["CreditorAgent"]["Commission"]["Amount"]["Value"]),2)
        cla_commission_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["DebtorAgent"]["Commission"]["Amount"]["Value"]),2)
        itf_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["TransactionTax"]),2)
    
        if flag_mismo_cliente == "M":
            itf_value = 0.00
            
        monto_total_debitado_cliente = round(float(itf_value + round(float(request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value),2) + accrued_fee_amount),2)
        if monto_total_debitado_cliente != request_data.Transaction.Amount.Value:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"El monto total a transferir es incorrecto"
                )]
            )
        
        if (round(float(accrued_fee_amount + itf_value),2)) != round(float(request_data.Transaction.Commission.Amount.Value),2):
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"El monto de la comisión es incorrecto"
                )]
            )
            
        #========================================================
        # EXTRAE IDS CORRESPONDIENTE A CADA CONCEPTO, REFACTORIZAR
        #========================================================
            
        cce_commission_id = self.__common_helper.ExtractCCECommissionId(concept_details)
        cla_commission_id = self.__common_helper.ExtractCLACommissionId(concept_details)
        itf_id = self.__common_helper.ExtractItfId(concept_details)
        
        concept_details_list = self.__common_helper.PopulateCommissionEntity(concept_details,itf_value,cce_commission_value,cla_commission_value)

        valor_comision_cce = next((item['Commission']['Amount']['Value'] for item in concept_details_list if item['ConceptTypeIdentifier'] == int(cce_commission_id)),None)

        if not all (c in "0123456789abcdefABCDEF" for c in json_consulta_request["messageIdentification"]):
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Traza de consulta inválida, debe contener valores hexadecimales"
                )]
            )

        trace_encoded = self.__common_helper.ConvertToNumericStringTrace(json_consulta_request["messageIdentification"])

        create_transfer_order_request = {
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
                        "Identification": "0849"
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
        
        orden_base_uri = os.environ.get("URI_TRANFS_ORDEN", "").strip('/')
        orden_uri = os.environ.get("URI_TRANFS_ORDEN_CREATE", "").strip('/')
        
        full_uri = f"{self.__base_uri_transf}/{orden_base_uri}/{orden_uri}"
        
        try:
            generar_orden_response: HttpResponseEntity = await self.__builder_api_client.http(full_uri
                                                                    ).headers({
                                                                        "channelIdentification": channelIdentification,
                                                                        "messageIdentification": json_consulta_request["cceTrace"]
                                                                    }).post(body=create_transfer_order_request)
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al crear la orden de transferencia :: {str(ex)}"
                )]
            )

        #========================================================
        # IMPRIME DATOS PARA MOTIVOS DE PRUEBAS - RETIRAR CUANDO PASE A QA
        #========================================================

        # print("------------------------------------------")
        # print(f"""
        # Orden request:
        # {str(create_transfer_order_request).replace("None","null")}
        # """)
        # print(f"""
        # Orden response:
        # {str(generar_orden_response.Content).replace("None","null")}
        # """)
        # print("------------------------------------------")

        if 'errors' in generar_orden_response.Content:
            error_list = generar_orden_response.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]            
            return CreateTransferOrderResponse(CreateExternalTransfersResponse=None,errors=field_error_entities)
        
        try:
            order_mongo_id = await self.__mongo_command.get_id_log_by_parentId(consulta_transf_data.idLogger)
            
        except Exception as ex:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Error al consultar base de datos :: {str(ex)}"
                )]
            )

        orden_generada_res = generar_orden_response.Content["CreateExternalTransfersResponse"]

        account_balance = [Balance( # capa de sistema regresando datos en otro orden
            BalanceType=item["BalanceAmount"],
            BalanceAmount=item["BalanceType"]
        ) for item in orden_generada_res["AccountBalances"]]

        money_transf_instruction = MoneyTransferInstruction(
            MoneyTransferInstructionAmount=MoneyTransferInstructionAmount(
                Value=monto_total_debitado_cliente
            ),
            Commission=Commission(
                Amount=CommissionAmount(
                    Value=accrued_fee_amount
                )
            ),
            TransactionTax=itf_value
        )
        
        # decimal_value = Decimal(str(request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value))
        
        money_transfer_transaction = MoneyTransferTransaction(
            MoneyTransferTransactionAmount=MoneyTransferTransactionAmount(
                Value=request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value
            )
        )

        response_date = orden_generada_res["Transaction"]["ResponseDate"]
        response_time = orden_generada_res["Transaction"]["ResponseTime"]

        datetime_str = f"{response_date} {response_time}"
        datetime_obj = datetime.strptime(datetime_str, "%m/%d/%Y %H:%M:%S.%f")

        formatted_datetime = datetime_obj.strftime("%Y-%m-%dT%H:%M:%SZ")
        response_data = CreateExternalTransfersResponse(
            ResponseCode=orden_generada_res["Transaction"]["ResponseCode"],
            InstructionIdentification=str(order_mongo_id),
            TransactionDateTime=formatted_datetime if formatted_datetime is not None else "",
            AccountBalances=account_balance,
            MoneyTransferInstruction=money_transf_instruction,
            MoneyTransferTransaction=money_transfer_transaction
        )
        
        return CreateTransferOrderResponse(
            CreateExternalTransfersResponse=response_data,
            errors=None
        )