from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency

from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Domain.Entity.TransferOrderEntity.RegisterExternalTransfersResponseEntity import RegisterExternalTransfersResponseEntity 
from TransferOrder.Domain.Entity.TransferOrderEntity.RetrieveTransferDataEntity import RetrieveExternalTransfersDataResponse
from TransferOrder.Domain.Entity.RegisterOrderEntity import RegisterOrderEntity

from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest

from typing import Optional
import logging

import urllib.request
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class TransferOrderCommand (ITransferOrderInfrastructure):    
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.logger = logging.getLogger(__name__)

    logging.basicConfig(level=logging.INFO)
    
    async def get_transfer_order_data(self, channelIdentification:str = None, messageIdentification:str = None, typeOfIdentification:int = None, identityCardNumber:str = None, identificationOrContactInformation:int = None, identificationOrContactValue:str = None, financialInstitutionIdentification:int = None, currencyInternalIdentifier:int = None) -> RetrieveExternalTransfersDataResponse:

        serviceRequest = {
            "RetrieveExternalTransfers": {
                "CreditorAgent": {
                    "FinancialInstitution": {
                        "Identification": "110"
                    }
                },
                "Transaction": {
                    "InstructionIdentification": "1",
                    "CreationDate": "20241205",
                    "CreationTime": "120000",
                    "OriginalCreationDate": "20240530",
                    "OriginalCreationTime": "080000"
                },
                "CurrencyCodeIdentifier": 604
            }
        }

        errors = []

        try:
            result: HttpResponseEntity = await self.__builder_api_client.http(CommissionsSetting.URL_BASE.value
                                            ).endpoint(CommissionsSetting.PATH_REGISTER.value
                                            ).headers(
                                                {
                                                    "channelIdentification": channelIdentification if channelIdentification is not None else None,
                                                    "messageIdentification": messageIdentification if messageIdentification is not None else None,
                                                }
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

    async def register_transfer_order(self, channelIdentification:str = None, messageIdentification: str = None, commissionCode: str = None, request:Optional[RegisterOrderEntity] = None) -> RegisterExternalTransfersResponseEntity:

        if channelIdentification is None and messageIdentification is None and transactionReference is None and transactionChannelReference is None and identificationOrContactInformation is None and interplazaTransactionIndicator is None and financialInstitutionIdentification is None:
            
            result:HttpResponseEntity = await self.__builder_api_client.http(CommissionsSetting.URL_BASE.value 
                            ).endpoint(CommissionsSetting.PATH_RETRIEVE.value
                            ).get()
            pass
        
        result: HttpResponseEntity = self.__builder_api_client.http(CommissionsSetting.URL_BASE.value
                                ).endpoint(CommissionsSetting.PATH_RETRIEVE.value)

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