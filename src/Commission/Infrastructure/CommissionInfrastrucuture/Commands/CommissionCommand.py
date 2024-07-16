from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency

from Commission.Domain.Entity.RegisterEntity.RegisterCommissionRequest import RegisterCommissionRequest
from Commission.Domain.Entity.RegisterCommissionResponseEntity import RegisterCommissionResponseEntity, RegisterExternalTransfersResponse
from Commission.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from Commission.Domain.Entity.RetrieveCommissionResponseEntity import RetrieveCommissionResponseEntity
from Commission.Domain.Entity.Response.RegisterResponseEntity import RegisterResponseEntity
from Commission.Domain.Entity.Response.RetrieveExternalTransfersResponse import Commission
from Commission.Infrastructure.CommissionInfrastrucuture.CommissionsSetting import CommissionsSetting
from Commission.Domain.Interfaces.ICommissionInfrastructure import ICommissionInfrastructure
from Commission.Domain.Entity.Response.RetrieveResponseEntity import RetrieveResponseEntity
from Commission.Domain.Entity.Response.RetrieveExternalTransfersResponse import RetrieveExternalTransfersResponse, Amount, VariableAmount, Transaction, Channel, IdentificationOrContactInformation, CreditorAgent, FinancialInstitutionIdentification, CurrencyDetails, Product, CommissionItem
from Commission.Domain.Entity.UpdateCommissionResponseEntity import UpdateCommissionResponseEntity, UpdateExternalTransfersResponse
from Commission.Domain.Entity.UpdateEntity.UpdateCommissionRequest import UpdateCommissionRequest
from Commission.Domain.Entity.ExecuteCommissionResponseEntity import ExecuteCommissionResponseEntity, ExecuteExternalTransfersResponseEntity, AgentCommissionEntity, ConceptDetailEntity, ExecuteCommissionEntity, ExecuteAmountEntity, ExecuteFinancialInstitutionEntity,ChargeBearerEntity
from Commission.Domain.Entity.Response.RetrieveExternalTransfersResponse import RetrieveAccount,RetrievePersonIdentification

from Core.Application.Adpaters.ComisionesCCE.EasyResponseHelper import EasyResponseHelper
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest

from dotenv import dotenv_values
from typing import Optional
import logging
import os

import urllib.request
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class CommissionCommand (ICommissionInfrastructure):    
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.logger = logging.getLogger(__name__)

    logging.basicConfig(level=logging.INFO)
    
    async def register_commission(self, channelIdentification: str, messageIdentification: str, request: RegisterCommissionRequest) -> RegisterCommissionResponseEntity:

        baseUri = os.environ.get("URI_BASE")
        uriCommission = os.environ.get("URI_COMISIONES_CCE")
        uriEndpoint = os.environ.get("URI_COMISIONES_CCE_REGISTRAR")

        request_body = {
            "RegisterExternalTransfers": {
                "Account": {
                    "AccountType": {
                        "AccountTypeIdentifier": request.RegisterExternalTransfers.Account.AccountType.AccountTypeIdentifier
                    }
                },
                "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeIdentifier": request.RegisterExternalTransfers.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Product": {
                    "Module": {
                        "ModuleReference": request.RegisterExternalTransfers.Product.Module.ModuleReference
                    },
                    "Channel": {
                        "ChannelReference": request.RegisterExternalTransfers.Product.Channel.ChannelReference,
                        "ChannelDescription": request.RegisterExternalTransfers.Product.Channel.ChannelDescription
                    },
                    "ProductIdentification": {
                        "Identifier": request.RegisterExternalTransfers.Product.ProductIdentification.Identifier
                    }
                },
                "Transaction": {
                    "TransactionTypeIdentifier": request.RegisterExternalTransfers.Transaction.TransactionTypeIdentifier,
                    "TransactionTypeName": request.RegisterExternalTransfers.Transaction.TransactionTypeName,
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": request.RegisterExternalTransfers.Transaction.CurrencyDetails.CurrencyInternalIdentifier,
                        "CurrencyCodeIdentifier": request.RegisterExternalTransfers.Transaction.CurrencyDetails.CurrencyCodeIdentifier,
                        "CurrencyCode": request.RegisterExternalTransfers.Transaction.CurrencyDetails.CurrencyCode,
                        "CurrencyName": request.RegisterExternalTransfers.Transaction.CurrencyDetails.CurrencyName
                    },
                    "Channel": {
                        "ChannelReference": request.RegisterExternalTransfers.Transaction.Channel.ChannelReference,
                        "ChannelDescription": request.RegisterExternalTransfers.Transaction.Channel.ChannelDescription
                    }
                },
                "IdentificationOrContactInformation": {
                    "Identification": request.RegisterExternalTransfers.IdentificationOrContactInformation.Identification,
                    "Name": request.RegisterExternalTransfers.IdentificationOrContactInformation.Name
                },
                "FinancialInstitution": {
                    "Identification": request.RegisterExternalTransfers.FinancialInstitution.Identification,
                    "Name": request.RegisterExternalTransfers.FinancialInstitution.Name
                },
                "Commissions": {
                    "InterplazaTransactionIndicator": request.RegisterExternalTransfers.Commissions.InterplazaTransactionIndicator,
                    "VariableRateIndicator": request.RegisterExternalTransfers.Commissions.VariableRateIndicator,
                    "MonthlyFreeOperationCount": request.RegisterExternalTransfers.Commissions.MonthlyFreeOperationCount,
                    "ActiveCommissionIndicator": request.RegisterExternalTransfers.Commissions.ActiveCommissionIndicator,
                    "Amount": {
                        "Value": request.RegisterExternalTransfers.Commissions.Amount.Value,
                    },
                    "VariableAmount": {
                        "MinimumValue": request.RegisterExternalTransfers.Commissions.VariableAmount.MinimumValue,
                        "MaximumValue": request.RegisterExternalTransfers.Commissions.VariableAmount.MaximumValue
                    }
                }
            }
        }

        errors = []

        endpoint = uriCommission + uriEndpoint
        
        try:
            headers = {
                "channelIdentification": channelIdentification,
                "messageIdentification": messageIdentification,
            }
            headers = {k: v for k, v in headers.items() if v is not None}

            result: HttpResponseEntity = await self.__builder_api_client.http(baseUri
                                                ).endpoint(endpoint
                                                ).headers(headers
                                                ).post(body=request_body)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión al URL: {ce}")
            

        if "errors" in result.Content:
            errors = [
                FieldErrorEntity(
                    status_code=item["status_code"],
                    status="WARNING",
                    message=item["message"]
                )
                for item in result.Content["errors"]
            ]
            response = RegisterCommissionResponseEntity(RegisterExternalTransfersResponse=None,error=errors)
            
            return response
        
        return RegisterCommissionResponseEntity(
            RegisterExternalTransfersResponse = RegisterExternalTransfersResponse (
                Code = 100,
                Message = "Transacción OK"
            ) if result.StatusCode == 200 else None,
            error = errors if len(errors) > 0 else None
        )

    async def update_commission(self, channelIdentification:str, messageIdentification:str, commissionCode:str, request: UpdateCommissionRequest) -> UpdateCommissionResponseEntity:

        baseUri = os.environ.get("URI_BASE")
        uriCommission = os.environ.get("URI_COMISIONES_CCE")
        uriEndpoint = os.environ.get("URI_COMISIONES_CCE_ACTUALIZAR")

        request_body = {
            "UpdateExternalTransfers": {
                "Account": {
                    "AccountType": {
                        "AccountTypeIdentifier": request.UpdateExternalTransfers.Account.AccountType.AccountTypeIdentifier
                    }
                },
                "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeIdentifier": request.UpdateExternalTransfers.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Product": {
                    "Module": {
                        "ModuleReference": request.UpdateExternalTransfers.Product.Module.ModuleReference
                    },
                    "Channel": {
                        "ChannelReference": request.UpdateExternalTransfers.Product.Channel.ChannelReference,
                        "ChannelDescription": request.UpdateExternalTransfers.Product.Channel.ChannelDescription
                    },
                    "ProductIdentification": {
                        "Identifier": request.UpdateExternalTransfers.Product.ProductIdentification.Identifier
                    }
                },
                "Transaction": {
                    "TransactionTypeIdentifier": request.UpdateExternalTransfers.Transaction.TransactionTypeIdentifier,
                    "TransactionTypeName": request.UpdateExternalTransfers.Transaction.TransactionTypeName,
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": request.UpdateExternalTransfers.Transaction.CurrencyDetails.CurrencyInternalIdentifier,
                        "CurrencyCodeIdentifier": request.UpdateExternalTransfers.Transaction.CurrencyDetails.CurrencyCodeIdentifier,
                        "CurrencyCode": request.UpdateExternalTransfers.Transaction.CurrencyDetails.CurrencyCode,
                        "CurrencyName": request.UpdateExternalTransfers.Transaction.CurrencyDetails.CurrencyName
                    },
                    "Channel": {
                        "ChannelReference": request.UpdateExternalTransfers.Transaction.Channel.ChannelReference,
                        "ChannelDescription": request.UpdateExternalTransfers.Transaction.Channel.ChannelDescription
                    }
                },
                "IdentificationOrContactInformation": {
                    "Identification": request.UpdateExternalTransfers.IdentificationOrContactInformation.Identification,
                    "Name": request.UpdateExternalTransfers.IdentificationOrContactInformation.Name
                },
                "FinancialInstitution": {
                    "Identification": request.UpdateExternalTransfers.FinancialInstitution.Identification,
                    "Name": request.UpdateExternalTransfers.FinancialInstitution.Name
                },
                "Commissions": {
                    "InterplazaTransactionIndicator": request.UpdateExternalTransfers.Commissions.InterplazaTransactionIndicator,
                    "VariableRateIndicator": request.UpdateExternalTransfers.Commissions.VariableRateIndicator,
                    "MonthlyFreeOperationCount": request.UpdateExternalTransfers.Commissions.MonthlyFreeOperationCount,
                    "ActiveCommissionIndicator": request.UpdateExternalTransfers.Commissions.ActiveCommissionIndicator,
                    "Amount": {
                        "Value": request.UpdateExternalTransfers.Commissions.Amount.Value
                    },
                    "VariableAmount": {
                        "MinimumValue": request.UpdateExternalTransfers.Commissions.VariableAmount.MinimumValue,
                        "MaximumValue": request.UpdateExternalTransfers.Commissions.VariableAmount.MaximumValue
                    }
                }
            }
        }
        query:HttpResponseEntity = self.__builder_api_client.http(baseUri).endpoint(uriCommission + uriEndpoint)
                                
        if channelIdentification is not None:
            query.headers({"channelIdentification": channelIdentification})

        if messageIdentification is not None:
            query.headers({"messageIdentification":messageIdentification})

        if commissionCode is not None:
            query.queries({'commissionCode': commissionCode})
            
        try:
            result = await query.patch(body=request_body)
        except ConnectionError as ce:
            raise ConnectionErrorException(f"Error de conexión al URL: {ce}")

        errors = []
        
        if "errors" in result.Content:
            errors = [
                FieldErrorEntity(
                    status_code=item["status_code"],
                    status="WARNING",
                    message=item["message"]
                )
                for item in result.Content["errors"]
            ]
            response = UpdateCommissionResponseEntity(UpdateExternalTransfersResponse=None,error=errors)

            return response

        return UpdateCommissionResponseEntity(
            UpdateExternalTransfersResponse = UpdateExternalTransfersResponse (
                Code = 100,
                Message = "Transacción OK"
            ) if result.StatusCode == 200 else None,
            error = errors if len(errors) > 0 else None
        )

    async def retrieve_commission(self, channelIdentification:str = None, 
                                        messageIdentification:str = None, 
                                        transactionReference:int = None,
                                        transactionChannelReference:int = None,
                                        identificationOrContactInformation:int = None, 
                                        interplazaTransactionIndicator: bool = None,
                                        financialInstitutionIdentification: int = None) -> RetrieveCommissionResponseEntity:

        baseUri = os.environ.get("URI_BASE")
        uriCommission = os.environ.get("URI_COMISIONES_CCE")
        uriEndpoint = os.environ.get("URI_COMISIONES_CCE_LISTAR")
        
        if channelIdentification is None and messageIdentification is None and transactionReference is None and transactionChannelReference is None and identificationOrContactInformation is None and interplazaTransactionIndicator is None and financialInstitutionIdentification is None:
                      
            result:HttpResponseEntity = await self.__builder_api_client.http(baseUri 
                            ).endpoint(uriCommission + uriEndpoint
                            ).get()
            pass

        result: HttpResponseEntity = self.__builder_api_client.http(baseUri
                                ).endpoint(uriCommission + uriEndpoint)

        if channelIdentification is not None:
            result.headers({"channelIdentification": channelIdentification})

        if messageIdentification is not None:
            result.headers({"messageIdentification":messageIdentification})

        if transactionReference is not None:
            result.query("transactionReference", transactionReference)

        if transactionChannelReference is not None:
            result.query("transactionChannelReference", transactionChannelReference)

        if identificationOrContactInformation is not None:
            result.query("identificationOrContactInformation", identificationOrContactInformation)

        if interplazaTransactionIndicator is not None:
            result.query("interplazaTransactionIndicator", interplazaTransactionIndicator)

        if financialInstitutionIdentification is not None:
            result.query("financialInstitutionIdentification", financialInstitutionIdentification)

        try:
            result = await result.get()
        except ConnectionError as ce:
            raise ConnectionErrorException(f"Error de conexión al URL: {ce}")

        errors = []
        
        if "errors" in result.Content:
            errors = [
                FieldErrorEntity(
                    status_code=item["status_code"],
                    status="WARNING",
                    message=item["message"]
                )
                for item in result.Content["errors"]
            ]
            response = RetrieveCommissionResponseEntity(RetrieveExternalTransfersResponse=None,error=errors)

            return response

        data = result.Content.get("RetrieveExternalTransfersResponse", {}).get("Commissions", [])

        commissions_list = []

        for item in data:
            commission = CommissionItem(
                Commission=Commission(
                    Account=RetrieveAccount(**item['Comission']['Account']),
                    PersonIdentification=RetrievePersonIdentification(**item['Comission']['PersonIdentification']),
                    Code=item['Comission']["Code"],
                    ActiveComissionIndicator=item['Comission']["ActiveComissionIndicator"],
                    MonthlyFreeOperationCount=item['Comission']["MonthlyFreeOperationCount"],
                    InterplazaTransactionIndicator=item['Comission']["InterplazaTransactionIndicator"],
                    VariableRateIndicator=item['Comission']["VariableRateIndicator"],
                    Amount=Amount(**item['Comission']["Amount"]),
                    VariableAmount=VariableAmount(**item['Comission']["VariableAmount"]),
                    Transaction=Transaction(**item['Comission']["Transaction"]),
                    Product=Product(**item['Comission']["Product"]),
                    IdentificationOrContactInformation=IdentificationOrContactInformation(**item['Comission']["IdentificationOrContactInformation"]),
                    CreditorAgent=CreditorAgent(**item['Comission']['CreditorAgent']),
                    CurrencyDetails=CurrencyDetails(**item["Comission"]["CurrencyDetails"])
                )
            )
            
            commissions_list.append(commission)

        response_entity = RetrieveCommissionResponseEntity(
            RetrieveExternalTransfersResponse=RetrieveExternalTransfersResponse(Commissions=commissions_list) if "RetrieveExternalTransfersResponse" in result.Content and len(result.Content["RetrieveExternalTransfersResponse"]) > 0 else None,
            error=[FieldErrorEntity(**item) for item in result.Content["errors"]] if "errors" in result.Content else None
        )

        return response_entity    
    
    async def execute_commission(self, 
        request: Optional[ExecuteCommissionRequest] = None,
        channelIdentification:str = None, 
        messageIdentification:str = None) -> ExecuteCommissionResponseEntity: 
    
        if channelIdentification == None: channelIdentification = ""
        if messageIdentification == None: messageIdentification = ""
        
        errors = []

        if request is None:
            errors = [
                FieldErrorEntity(
                    status_code="400",
                    status="WARNING",
                    message="El body no puede estar vacio"
                )
            ]
            response = ExecuteCommissionResponseEntity(UpdateExternalTransfersResponse=None,error=errors)

            return response

        baseUri = os.environ.get("URI_BASE")
        uriCommission = os.environ.get("URI_COMISIONES_CCE")
        uriEndpoint = os.environ.get("URI_COMISIONES_CCE_CALCULAR")

        request_body = {
            "ExecuteExternalTransfers": {
                "Account": {
                    "AccountIdentification": {
                        "IdentifierValue": {
                            "Value": request.ExecuteExternalTransfers.Account.AccountIdentification.IdentifierValue.Value
                        }
                    },
                    "AccountType": {
                        "AccountTypeValue": request.ExecuteExternalTransfers.Account.AccountType.AccountTypeValue,
                        "AccountTypeIdentifier": request.ExecuteExternalTransfers.Account.AccountType.AccountTypeIdentifier
                    }
                },
                "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeValue": request.ExecuteExternalTransfers.PersonIdentification.PersonType.PersonTypeValue,
                        "PersonTypeIdentifier": request.ExecuteExternalTransfers.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Location": {
                    "LocationCode": request.ExecuteExternalTransfers.Location.LocationCode
                },
                "Transaction": {
                    "TransactionTypeIdentifier": request.ExecuteExternalTransfers.Transaction.TransactionTypeIdentifier,
                    "Amount": {
                        "Value": request.ExecuteExternalTransfers.Transaction.Amount.Value
                    },
                    "Channel": {
                        "ChannelReference": request.ExecuteExternalTransfers.Transaction.Channel.ChannelReference,
                        "ChannelDescription": request.ExecuteExternalTransfers.Transaction.Channel.ChannelDescription
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": request.ExecuteExternalTransfers.Transaction.CurrencyDetails.CurrencyInternalIdentifier,
                        "CurrencyCodeIdentifier": request.ExecuteExternalTransfers.Transaction.CurrencyDetails.CurrencyCodeIdentifier,
                        "CurrencyCode": request.ExecuteExternalTransfers.Transaction.CurrencyDetails.CurrencyCode,
                        "CurrencyName": request.ExecuteExternalTransfers.Transaction.CurrencyDetails.CurrencyName
                    }
                },
                "Product": {
                    "ProductIdentification": {
                        "Identifier": request.ExecuteExternalTransfers.Product.ProductIdentification.Identifier
                    },
                    "Channel": {
                        "ChannelReference":  request.ExecuteExternalTransfers.Product.Channel.ChannelReference,
                        "ChannelDescription": request.ExecuteExternalTransfers.Product.Channel.ChannelDescription
                    }
                },
                "CreditorAgent": {
                    "Location": {
                        "LocationCode": request.ExecuteExternalTransfers.CreditorAgent.Location.LocationCode
                    },
                    "FinancialInstitution": {
                        "Identification": request.ExecuteExternalTransfers.CreditorAgent.FinancialInstitution.Identification
                    }
                },
                "IdentificationOrContactInformation": {
                    "Identification": request.ExecuteExternalTransfers.IdentificationOrContactInformation.Identification
                }
            }
        }

        try:

            result:HttpResponseEntity = await self.__builder_api_client.http(baseUri
                                    ).endpoint(uriCommission + uriEndpoint
                                    ).headers({"channelIdentification": channelIdentification,
                                    "messageIdentification":messageIdentification}
                                    ).post(body=request_body)
        
        except ConnectionError as ce:
            raise ConnectionErrorException(f"Error de conexión al URL: {ce}")


        if "errors" in result.Content:
            errors = [
                FieldErrorEntity(
                    status_code=item["status_code"],
                    status="WARNING",
                    message=item["message"]
                )
                for item in result.Content["errors"]
            ]
            response = ExecuteCommissionResponseEntity(ExecuteExternalTransfersResponseEntity=None,error=errors)

            return response

        data = result.Content["ExecuteExternalTransfersResponse"]
        
        return ExecuteCommissionResponseEntity(
            ExecuteExternalTransfersResponseEntity = ExecuteExternalTransfersResponseEntity (
                AccruedFeeAmount = data["AccruedFeeAmount"],
                TransactionTax = data["TransactionTax"],
                CreditorAgent=AgentCommissionEntity(
                    Commission=ExecuteCommissionEntity(
                        Amount=ExecuteAmountEntity(
                            Value=data["CreditorAgent"]["Commission"]["Amount"]["Value"]
                        )
                    )
                ),
                DebtorAgent=AgentCommissionEntity(
                    Commission=ExecuteCommissionEntity(
                        Amount=ExecuteAmountEntity(
                            Value=data["DebtorAgent"]["Commission"]["Amount"]["Value"]
                        )
                    )
                ),
                ConceptDetails=[
                    ConceptDetailEntity(
                        TransactionScopeTypeName=item["TransactionScopeTypeName"],
                        ConceptTypeIdentifier=item["ConceptTypeIdentifier"],
                        ConceptName=item["ConceptName"],
                        ConceptDescription=item["ConceptDescription"],
                        FinancialInstitution=ExecuteFinancialInstitutionEntity(
                            Identification=item["FinancialInstitution"]["Identification"],
                            Name=item["FinancialInstitution"]["Name"]
                        ),
                        Commission=ExecuteCommissionEntity(
                            Amount=ExecuteAmountEntity(
                                Value=item["Commission"]["Amount"]["Value"]
                            )
                        ),
                        ChargeBearer=ChargeBearerEntity(
                            BorneByCreditor=item["ChargeBearer"]["BorneByCreditor"]
                        )
                    ) for item in data["ConceptDetails"]
                ],
            ) if len(result.Content) > 0 else None,
            error = [FieldErrorEntity(**item) for item in result.Content["error"]] if "error" in result.Content else None
        )