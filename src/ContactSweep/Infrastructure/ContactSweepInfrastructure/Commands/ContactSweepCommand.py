from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency

from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper

from ContactSweep.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from ContactSweep.Domain.Entity.RetrieveContactSweepResponse import RetrieveContactSweepResponse
from ContactSweep.Domain.Entity.ContactSweepRequest import ContactSweepRequest

from typing import Optional
import logging

import urllib.request
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity

class ContactSweepCommand (IContactSweepInfrastructure):    
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.logger = logging.getLogger(__name__)

    logging.basicConfig(level=logging.INFO)
    
    async def get_contactsweep_data(self, channelIdentification:str = None, messageIdentification:str = None, request:ContactSweepRequest = None) -> RetrieveContactSweepResponse:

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
