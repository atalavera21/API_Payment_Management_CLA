from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity, EvaluateContactSweepResponse, ContactListItem, Contact, BankingServiceDetail, CreditorAgent as CreditorAgentContactSweep, FinancialInstitution as FinancialInstitutionContactSweep
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity, RetrieveExternalTransfersResponse, Creditor, CreditorAgent, Debtor, PartyIdentification, Account, PhoneAddress, BankOperation, Location, FinancialInstitution, PersonName, BankAccount
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity 

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import CreateTransferOrderResponse

from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Domain.Entity.CurrencyEntity import CurrencyEntity

from TransferOrder.Domain.Enums.TipoCuentaEnum import TipoCuenta
from TransferOrder.Domain.Enums.ModalidadConsultaCCIEnum import ModalidadConsultaCCIEnum

from typing import Optional

import json
import os
import logging

class TransferOrderCommand (ITransferOrderInfrastructure):
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.__mongo_command: ILoggerApplication = get_dependency(ILoggerApplication)
        self.logger = logging.getLogger(__name__)
        self.__base_uri_consulta = os.environ.get("URI_BASE", "").rstrip('/')
        self.__base_uri_transf = os.environ.get("URI_BASE_TRANSF", "").rstrip('/')
        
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
                    message=f"Los siguientes campos no pueden ir vacios: {datos_vacios}"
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
            
            raise Exception(f"Error al consultar servidor :: {str(ex)}")
        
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
                    message=f"Los siguiente campos no pueden estar vacios {datos_vacios}"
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
                                                                "idSectorEconomico": 0
                                                            }).get()
        except Exception as ex:
            raise Exception(f"Error al consultar datos del cliente :: {str(ex)}")
        
        def validarSegundoNombreExiste(primer_nombre:Optional[str], segundo_nombre:Optional[str]) -> Optional[str]:
            if primer_nombre == "" and segundo_nombre == "":
                return "" 
            
            if segundo_nombre == "":
                return primer_nombre
            
            return f"{primer_nombre} {segundo_nombre}"
        
        def convertirCanalCLA(channel:str) -> Optional[str]:
            if channel == '1':
                return '90'
            elif channel == '11':
                return '52'
        
        canal_operacion = convertirCanalCLA(request_data.channelIdentification)
        
        datos_debtor = consulta_cliente_data.Content["data"]
        debtor_full_nombre = f"{datos_debtor['cApellPaterno']} {datos_debtor['cApellMaterno']} {validarSegundoNombreExiste(datos_debtor['cPrimerNombre'], datos_debtor['cSegundoNombre'])}"
        contexto_transf = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')

        tipo_persona = "N" if request_data.personTypeIdentifier == 1 else "J"
        
        numero_celular_creditor = ""
        numero_CCI_creditor = ""
        if request_data.identificationOrContactInformation == 2:
            numero_celular_creditor = request_data.identificationOrContactValue
            numero_CCI_creditor = f"{request_data.financialInstitutionIdentification[1:]}99999999999999999"
        else:
            numero_celular_creditor = "999999999"
            numero_CCI_creditor = request_data.identificationOrContactValue
            
        # serviceRequestDummy = {
        #     "RetrieveExternalTransfers": {
        #         "DebtorAgent": {
        #         "FinancialInstitution": {
        #             "Identification": "0849"
        #         }
        #         },
        #         "Debtor": {
        #         "PersonName": {
        #             "FullName": "RAMIREZ ZAMORA EFRAIN"
        #         },
        #         "PersonIdentification": {
        #             "PersonType": "N",
        #             "TypeOfIdentification": "1",
        #             "IdentityCardNumber": "02273495"
        #         },
        #         "Contact": {
        #             "PhoneNumber": None,
        #             "MobileNumber": "992022498"
        #         },
        #         "Location": {
        #             "Address": "JR PROGRESO SN CABANA"
        #         }
        #         },
        #         "CreditorAgent": {
        #         "FinancialInstitution": {
        #             "Identification": "0023"
        #         }
        #         },
        #         "Creditor": {
        #         "CreditCard": None,
        #         "Location": {
        #             "Address": None
        #         },
        #         "Contact": {
        #             "PhoneNumber": None,
        #             "MobileNumber": "992022498"
        #         },
        #         "Account": {
        #             "CCIIdentification": "02300121001311001976"
        #         }
        #         },
        #         "Transaction": {
        #             "Type": "320",
        #             "ProxyValue": None,
        #             "ProxyType": None,
        #             "Channel": {
        #                 "ChannelReference": "52"
        #             },
        #             "CurrencyDetails": {
        #                 "CurrencyInternalIdentifier": "1"
        #             }
        #         }
        #     }
        # }
        
        serviceRequest = {
            "RetrieveExternalTransfers": {
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": "0849"
                    }
                },
                "Debtor": {
                    "PersonName": {
                        "FullName": f"{debtor_full_nombre if debtor_full_nombre is not '' else None}"
                    },
                    "PersonIdentification": {
                        "PersonType": f"{tipo_persona if tipo_persona is not '' else None}",
                        "TypeOfIdentification": f"{request_data.typeOfIdentification if request_data.typeOfIdentification is not '' else None}",
                        "IdentityCardNumber": f"{request_data.identityCardNumber if request_data.identityCardNumber is not '' else None}"
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": f"{datos_debtor.get('cTelefono') if datos_debtor.get('cTelefono') is not '' else '999999999'}"
                    },
                    "Location": {
                        "Address": f"{datos_debtor.get('cDireccionDomicilio') if datos_debtor.get('cDireccionDomicilio') is not '' else None}"
                    }
                },
                "CreditorAgent": {
                    "FinancialInstitution": {
                        "Identification": f"{request_data.financialInstitutionIdentification if request_data.financialInstitutionIdentification is not None else None}"
                    }
                },
                "Creditor": {
                    "CreditCard": None,
                    "Location": {
                        "Address": None
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": f"{numero_celular_creditor if numero_celular_creditor is not '' else None}"
                    },
                    "Account": {
                        "CCIIdentification": f"{numero_CCI_creditor if numero_CCI_creditor is not '' else None}"
                    }
                },
                "Transaction": {
                    "Type": "320",
                    "ProxyValue": None,
                    "ProxyType": None,
                    "Channel": {
                        "ChannelReference": f"{canal_operacion if canal_operacion is not '' else None}"
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": f"{request_data.currencyInternalIdentifier if request_data.currencyInternalIdentifier is not None else None}"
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
                headers["messageIdentification"] = request_data.messageIdentification
        
            consulta_transf_data: HttpResponseEntity = await self.__builder_api_client.http(consulta_transf_full_uri
                                                                                    ).headers(headers
                                                                                    ).post(body=serviceRequest)
        except Exception as ex:
            raise Exception(f"Error al consultar servicio de consulta recurso transferencia :: {str(ex)}")
        
        if "errors" in consulta_transf_data.Content:
            error_list = consulta_transf_data.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]            
            return GetOrderDataResponseEntity(RetrieveExternalTransfersResponse=None,errors=field_error_entities)
        
        consulta_response = consulta_transf_data.Content["RetrieveExternalTransfersResponse"]
        agencia_creditor = consulta_response["Creditor"]["Account"]["CCIIdentification"][3:6] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
        codigo_entidad_destino = consulta_response["Creditor"]["Account"]["CCIIdentification"][:3]
        
        creditor = Creditor(
            PartyIdentification=PartyIdentification(
                IdentificationNumber=int(consulta_response["Creditor"]["PartyIdentification"]["Identification"]) if consulta_response["Creditor"]["PartyIdentification"]["Identification"] is not None else None,
                Name=consulta_response["Creditor"]["PartyIdentification"]["Name"] if consulta_response["Creditor"]["PartyIdentification"]["Name"] is not None else None 
            ),
            Account=Account(
                CCIIdentification=consulta_response["Creditor"]["Account"]["CCIIdentification"] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
            ),
            PhoneAddress=PhoneAddress(
                MobileNumber=consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] if consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] is not None else None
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
                    message=f"Los siguientes campos no pueden ir vacios {datos_vacios}"
                )]
            )
        
        request_data = request.CreateExternalTransfers
        
        try:
            consulta_transf_data = await self.__mongo_command.get_log(messageIdentification)
            
            consulta_transf_to_json_response = json.loads(consulta_transf_data.cJsonResponse)
            json_consulta_transf_response = consulta_transf_to_json_response["RetrieveExternalTransfersResponse"]
            
            consulta_transf_to_json_request = json.loads(consulta_transf_data.cJsonRequest)
            json_consulta_transf_request = consulta_transf_to_json_request["RetrieveExternalTransfers"]
            
        except Exception as ex:
            raise Exception(f"Error al consultar datos de consulta de transferencia :: {str(ex)}")
        
        uri_comisiones_cce_contexto = os.environ.get("URI_COMISIONES_CCE", "").strip('/')
        uri_comisiones_calculo = os.environ.get("URI_COMISIONES_CCE_CALCULAR", "").strip('/')
        
        cci_debtor = request_data.Debtor.Account.CCIIdentification
        id_cuenta_debtor = cci_debtor[6:-2].lstrip('0')
        codigo_entidad_destino = cci_debtor[:3]
        agencia_apertura_entidad_destino = cci_debtor[3:6]
        
        if consulta_transf_to_json_request["RetrieveExternalTransfers"]["Debtor"]["PersonIdentification"]["PersonType"] == "N":
            tipo_persona_tipo = "NATURAL"
            tipo_persona_id = 1
        elif consulta_transf_to_json_request["RetrieveExternalTransfers"]["Debtor"]["PersonIdentification"]["PersonType"] == "J":
            tipo_persona_tipo = "JURIDICA"
            tipo_persona_id = 2
        
        if request_data.CurrencyInternalIdentifier == 1:
            moneda_data = CurrencyEntity(
                CurrencyInternalIdentifier="1",
                CurrencyCodeIdentifier="604",
                CurrencyCode="PEN",
                CurrencyName="SOLES"
            )
        elif request_data.CurrencyInternalIdentifier == 2:
            moneda_data = CurrencyEntity(
                CurrencyInternalIdentifier="2",
                CurrencyCodeIdentifier="840",
                CurrencyCode="USD",
                CurrencyName="DÓLARES"
            )
        else:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Identificador de moneda fuera de rango"
                )]
            )
        
        if consulta_transf_to_json_request["RetrieveExternalTransfers"]["Transaction"]["Channel"]["ChannelReference"] == "52":
            modalidad = ModalidadConsultaCCIEnum(2)
        else:
            modalidad = ModalidadConsultaCCIEnum(1)
        
        comision_request = {
            "ExecuteExternalTransfers": {
                "Account": {
                    "AccountIdentification": {
                        "IdentifierValue": {
                            "Value": id_cuenta_debtor
                        }
                    },
                    "AccountType": {
                        "AccountTypeValue": "INDIVIDUAL", # De donde obtener
                        "AccountTypeIdentifier": 1
                    }
                },
                "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeValue": tipo_persona_tipo, # 
                        "PersonTypeIdentifier": tipo_persona_id
                    }
                },
                "Location": {
                    "LocationCode": 64 # De donde obtener
                },
                "Transaction": {
                    "TransactionTypeIdentifier": 210, #modificar capa sistema RETIRO DE TRANSFERENCIA INTERBANCARIA CCE se esta usando id pero puede cambiar en prod, mandar en duro en sistema
                    "Amount": {
                        "Value": request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value
                    },
                    "Channel": {
                        "ChannelReference": channelIdentification,
                        "ChannelDescription": ""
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
                        "Identifier": 47 # consulta cuenta sistema
                    },
                    "Channel": {
                        "ChannelReference": 1, # canal de apertura 
                        "ChannelDescription": "VENTANILLA"
                    }
                },
                "CreditorAgent": {
                    "Location": {
                        "LocationCode": agencia_apertura_entidad_destino
                    },
                    "FinancialInstitution": {
                        "Identification": f"0{codigo_entidad_destino}"
                    }
                },
                "IdentificationOrContactInformation": {
                    "Identification": modalidad.value
                }
            }
        }
        
        try:
            
            full_uri_comision = f"{self.__base_uri_transf}/{uri_comisiones_cce_contexto}/{uri_comisiones_calculo}"
            self.__builder_api_client.http(full_uri_comision)
            
        
            
        except Exception as ex:
            raise Exception(f"Error al consultar datos de comisiones :: {str(ex)}")
        
        flag_mismo_cliente = json_consulta_transf_response["Transaction"]["SameCustomerFlag"]
        
        codigo_entidad_destino = json_consulta_transf_request["CreditorAgent"]["FinancialInstitution"]["Identification"]
        
        create_transfer_order_request = {
            "CreateExternalTransfers": {
                "Transaction": {
                    "MessageTypeId": "0200", # estatico
                    "TransactionReference": None, # Opcional
                    "ReferenceTransactionId": json_consulta_transf_response["Transaction"]["InstructionIdentification"],
                    "Type": "320", # ESTATICO
                    "ApplicationCriteria": "M", # servicio comisiones plaza / interplaza
                    "SameCustomerFlag": flag_mismo_cliente, # indicador mismo cliente
                    "PurposeCode": "OTHR", # Concepto otro es correcto, estatico
                    "UnstructuredInformation": None, # Opcional
                    "GrossSalary": {
                        "Amount": {
                            "Value": None # Opcional
                        }
                    },
                    "SalaryPaymentIndicator": None, # Opcional
                    "MonthOfThePayment": None, # Opcional
                    "YearOfThePayment": None # Opcional
                },
                "Channel": {
                    "ChannelReference": channelIdentification # 52 intero - 90 ventanilla
                },
                "ConceptDetails": [ # datos comisiones
                    {
                        "ConceptTypeIdentifier": 9,
                        "Commission": {
                        "Amount": {
                            "Value": 5
                        }
                        },
                        "ChargeBearer": {
                        "BorneByDebtorAgent": False
                        }
                    },
                    {
                        "ConceptTypeIdentifier": 2,
                        "Commission": {
                        "Amount": {
                            "Value": 0.10
                        }
                        },
                        "ChargeBearer": {
                        "BorneByDebtorAgent": False
                        }
                    },
                    {
                        "ConceptTypeIdentifier": 102,
                        "Commission": {
                        "Amount": {
                            "Value": 30
                        }
                        },
                        "ChargeBearer": {
                        "BorneByDebtorAgent": True
                        }
                    }
                ],
                "Amount": {
                    "Value": request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value # monto transaccion
                },
                "CurrencyDetails": { # datos moneda
                    "CurrencyInternalIdentifier": moneda_data.CurrencyInternalIdentifier,
                    "CurrencyCodeIdentifier": moneda_data.CurrencyCodeIdentifier,
                    "CurrencyCode": moneda_data.CurrencyCode,
                    "CurrencyName": moneda_data.CurrencyName
                },
                "Commission": { ## comisione CCE
                    "Code": "0101",
                    "Amount": {
                        "Value": "80"
                    }
                },
                "CreditorAgent": {
                    "FinancialInstitution": {
                        "Identification": codigo_entidad_destino ## entidad destino
                    }
                },
                "Creditor": { # consulta datos
                    "CreditCard": None, # Opcional
                    "PersonName": {
                        "FullName": json_consulta_transf_response["Creditor"]["PartyIdentification"]["Name"]
                    },
                    "Location": {
                        "Address": None
                    },
                    "Contact": {
                        "PhoneNumber": None,
                        "MobileNumber": json_consulta_transf_response["Creditor"]["PhoneAddress"]["MobileNumber"]
                    },
                    "Account": {
                        "CCIIdentification": json_consulta_transf_response["Creditor"]["Account"]["CCIIdentification"]
                    }
                },
                "DebtorAgent": {
                    "FinancialInstitution": {
                        "Identification": "0849" # Estatico
                    }
                },
                "Debtor": { # consulta datos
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
                        "MobileNumber": "987654321"
                    },
                    "Location": {
                        "Address": None
                    },
                    "Account": {
                        "CCIIdentification": request_data.Debtor.Account.CCIIdentification #Opcional
                    }
                }
            }
        }
        
        
        