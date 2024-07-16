from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Domain.Entity.RegisterOrderEntity import RegisterOrderEntity
from TransferOrder.Domain.Entity.CreateTransferOrderRequest import CreateTransferOrderRequest

from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter, Header, Query
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

import os
import traceback
import logging
from typing import Optional

EasyResponse = EasyResponseHelper()
TransferOrderController = APIRouter(tags=["BQ - ExternalTransfers"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)

@TransferOrderController.get("/transfer-external/retrieve",response_model=ResponseAdapter)

async def get_data_transf(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    typeOfIdentification : Optional[int] = Query(None),
    identityCardNumber : Optional[str] = Query(None),
    identificationOrContactInformation : Optional[int] = Query(None),
    identificationOrContactValue : Optional[str] = Query(None),
    financialInstitutionIdentification : Optional[int] = Query(None),
    currencyInternalIdentifier : Optional[int] = Query(None),
):   

    data_type = os.getenv("DATA_TYPE")

    if data_type == "static":
        response = {
            "RetrieveExternalTransfersResponse": {
                "InstructionIdentification": "5f1a4342e318e8f44cf59b48",
                "Creditor": {
                "PartyIdentification": {
                    "IdentificationNumber": 45587745,
                    "Name": "Jhon Doe"
                },
                "Account": {
                    "CCIIdentification": "1234011-0052-89-0001234567856789"
                },
                "PhoneAddress": {
                    "MobileNumber": "+51998885474"
                },
                "BankOperation": {
                    "CustomerIndicator": True
                }
                },
                "CreditorAgent": {
                "Location": {
                    "LocationCode": 1
                },
                "FinancialInstitution": {
                    "Identification": "1"
                }
                },
                "Debtor": {
                "PersonName": {
                    "FullName": "Jhon James"
                },
                "BankAccounts": [
                    {
                    "AccountIdentification": "12345678901234",
                    "CCIIdentification": "00212345678901234567",
                    "ProductIdentification": 2
                    }
                ]
                }
            }
        } 
        return JSONResponse(
            status_code=200,
            content=jsonable_encoder(response)
        )

    try:
        # # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("client","get",{})

        data:ITransferOrderCaseApplication = get_dependency(ITransferOrderCaseApplication)
        response:ResponseAdapter = await data.get_transfer_order_data(channelIdentification, messageIdentification,typeOfIdentification,identityCardNumber,identificationOrContactInformation,identificationOrContactValue,financialInstitutionIdentification,currencyInternalIdentifier)
        return JSONResponse(
            status_code=response.status,
            content=jsonable_encoder(response)
        )
    
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Ocurrió el siguiente error: "+ str(ex)))
        )

@TransferOrderController.post("/transfer-external/create",response_model=ResponseAdapter)

async def register_commissions_cla(
    request: Optional[CreateTransferOrderRequest]=None, 
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None)
):
    data_type = os.getenv("DATA_TYPE")

    if data_type == "static":

        response = {
            "CreateExternalTransfersResponse": {
                "ResponseCode": "00",
                "InstructionIdentification": "5f1a4342e318e8f44cf59b48",
                "MoneyTransferInstruction": {
                "MoneyTransferInstructionAmount": {
                    "Value": 500
                }
                }
            }
        }

        return JSONResponse(
            status_code=200,
            content=jsonable_encoder(response)
        )

    try:
        # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("register","post",request)

        data:ITransferOrderCaseApplication = get_dependency(ITransferOrderCaseApplication)
        response:ResponseAdapter = await data.register_transfer_order(channelIdentification,messageIdentification,commissionCode,request)
        return JSONResponse(
            status_code=response.status,
            content=jsonable_encoder(response)
        )
    
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Ocurrió el siguiente error: "+ str(ex)))
        )
        # return JSONResponse(status_code=500,content=jsonable_encoder(EasyResponse.EasyBianErrorRespond("99",str(ex))))
