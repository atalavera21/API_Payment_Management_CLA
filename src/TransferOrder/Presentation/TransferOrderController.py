from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter, Header, Query, Body
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

from fastapi import Request
import traceback
import logging
from typing import Optional
from datetime import datetime
import json

EasyResponse = EasyResponseHelper()
TransferOrderController = APIRouter(tags=["BQ - ExternalTransfers"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)

@TransferOrderController.get("/external-transfers/retrieve",response_model=ResponseAdapter)

async def get_data_transf(
    request: Request, 
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    Authorization: Optional[str] = Header(None),
    typeOfIdentification : Optional[int] = Query(None),
    identityCardNumber : Optional[str] = Query(None),
    identificationOrContactInformation : Optional[int] = Query(None),
    identificationOrContactValue : Optional[str] = Query(None),
    financialInstitutionIdentification : Optional[str] = Query(None),
    currencyInternalIdentifier : Optional[int] = Query(None),
    personTypeIdentifier: Optional[int] = Query(None),
):   
    all_headers = dict(request.headers)
    Logger.critical(f"DNI: [{identityCardNumber}] | Authorization: {all_headers.get('authorization',all_headers.get('Authorization', ''))} | Headers: {all_headers}")

    try:
        request_data = GetDataTransferEntity(
            channelIdentification=channelIdentification,
            messageIdentification=messageIdentification[:-6],
            cceTrace=messageIdentification[-6:],
            typeOfIdentification=typeOfIdentification,
            identityCardNumber=identityCardNumber,
            identificationOrContactInformation=identificationOrContactInformation,
            identificationOrContactValue=identificationOrContactValue,
            financialInstitutionIdentification=financialInstitutionIdentification,
            currencyInternalIdentifier=currencyInternalIdentifier,
            personTypeIdentifier=personTypeIdentifier
        )

        # Save Data for tracking
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/external-transfers/retrieve","post",json.dumps(request_data.model_dump()) if request_data else None)

        data:ITransferOrderCaseApplication = get_dependency(ITransferOrderCaseApplication)
        response:ResponseAdapter = await data.get_transfer_order_data(request_data)
        instructionIdentificationLog = response.data["RetrieveExternalTransfersResponse"]["InstructionIdentification"] if response.data else None
        await tracker.close_log(id_tracker, json.dumps(response.data if response.data else response.dict()), instructionIdentificationLog)
        return JSONResponse(
            status_code=response.status,
            content=jsonable_encoder(response.data if response.data else response.dict())
        )
    
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Se ha producido un error inesperado, intente de nuevo mas tarde."))
        )

@TransferOrderController.post("/contact-sweep/evaluate",response_model=ResponseAdapter)

async def consulta_de_barrido(
    requestParams: Request, 
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    request: Optional[ContactSweepRequestEntity] = Body(None)
):
    all_headers = dict(request.headers)
    Logger.critical(f"DNI: [{identityCardNumber}] | Authorization: {all_headers.get('authorization',all_headers.get('Authorization', ''))} | Headers: {all_headers}")
    try:
        # Save Data for tracking
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/contact-sweep/evaluate","post",json.dumps(request.model_dump()) if request else None)

        data:ITransferOrderCaseApplication = get_dependency(ITransferOrderCaseApplication)
        response:ResponseAdapter = await data.contact_sweep_evaluate(channelIdentification,messageIdentification,request)
        await tracker.close_log(id_tracker, json.dumps(response.data))
        return JSONResponse(
            status_code=response.status,
            content=jsonable_encoder(response.data if response.data else response.dict())
        )
    
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Se ha producido un error inesperado, intente de nuevo mas tarde."))
        )
        
@TransferOrderController.post("/external-transfers/create",response_model=ResponseAdapter)

async def register_commissions_cla(
    requestParams: Request, 
    request: Optional[CreateTransferOrderRequest] = None, 
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None)
):
    all_headers = dict(request.headers)
    Logger.critical(f"DNI: [{identityCardNumber}] | Authorization: {all_headers.get('authorization',all_headers.get('Authorization', ''))} | Headers: {all_headers}")
    try:
        # Save Data for tracking
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/external-transfers/create","post",json.dumps(request.model_dump()) if request else None)

        data:ITransferOrderCaseApplication = get_dependency(ITransferOrderCaseApplication)
        response:ResponseAdapter = await data.create_transfer_order(channelIdentification,messageIdentification,request)
        await tracker.close_log(id_tracker, json.dumps(response.data))
        return JSONResponse(
            status_code=response.status,
            content=jsonable_encoder(response.data if response.data else response.dict())
        )
    
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Se ha producido un error inesperado, intente de nuevo mas tarde."))
        )
        # return JSONResponse(status_code=500,content=jsonable_encoder(EasyResponse.EasyBianErrorRespond("99",str(ex))))