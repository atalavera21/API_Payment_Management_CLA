from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterRequestEntity import ContactSweepRegisterRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateRequestEntity import ContactSweepUpdateRequestEntity

from TransferOrder.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication
from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter, Header, Query, Body
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

import traceback
import logging
from typing import Optional
import json

EasyResponse = EasyResponseHelper()
ContactSweepController = APIRouter(tags=["BQ - ContactSweep"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)

@ContactSweepController.post("/contact-sweep/phone/register",response_model=ResponseAdapter)   
async def register_phone(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    identificationForAccount: Optional[str] = Header(None),
    request: Optional[ContactSweepRegisterRequestEntity] = Body(None)
):
    try:
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/contact-sweep/phone/register","post",json.dumps(request.model_dump()) if request else None)
    
        data: IContactSweepCaseApplication = get_dependency(IContactSweepCaseApplication)
        response:ResponseAdapter = await data.contact_sweep_phone_register(channelIdentification, messageIdentification, identificationForAccount, request)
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

@ContactSweepController.patch("/contact-sweep/account/update", response_model=ResponseAdapter)
async def update_account(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    customerIdentificationNumber: Optional[str] = Header(None),
    request: Optional[ContactSweepUpdateRequestEntity] = Body(None)
):
    try:
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/contact-sweep/account/update","post",json.dumps(request.model_dump()) if request else None)
    
        data: IContactSweepCaseApplication = get_dependency(IContactSweepCaseApplication)
        response:ResponseAdapter = await data.contact_sweep_account_update(channelIdentification, messageIdentification, customerIdentificationNumber, request)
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

@ContactSweepController.patch("/contact-sweep/phone/control", response_model=ResponseAdapter)
async def control_phone(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    customerIdentificationNumber: Optional[str] = Header(None)
):
    try:
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log("/contact-sweep/phone/control","post", "")
    
        data: IContactSweepCaseApplication = get_dependency(IContactSweepCaseApplication)
        response:ResponseAdapter = await data.contact_sweep_phone_control(channelIdentification, messageIdentification, customerIdentificationNumber)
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