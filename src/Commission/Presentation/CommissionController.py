from Commission.Domain.Entity.RegisterEntity.RegisterCommissionRequest import RegisterCommissionRequest
from Commission.Application.Interfaces.ICommissionCaseApplication import ICommissionCaseApplication
from Commission.Domain.Entity.UpdateEntity.UpdateCommissionRequest import UpdateCommissionRequest
from Commission.Domain.Entity.ExecuteEntity.ExecuteCommissionRequest import ExecuteCommissionRequest

from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Adpaters.ComisionesCCE.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
import traceback
import logging
from typing import Optional

EasyResponse = EasyResponseHelper()
CommissionController = APIRouter(tags=["external-transfers"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)

@CommissionController.post("/external-transfers/execute",response_model=ResponseAdapter)

async def execute_commissions_cla(
    request:Optional[ExecuteCommissionRequest] = None,
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None)
):   

    try:
        # # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("client","get",{})

        data:ICommissionCaseApplication = get_dependency(ICommissionCaseApplication)
        response:ResponseAdapter = await data.execute_commission(request,channelIdentification, messageIdentification)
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

@CommissionController.post("/external-transfers/register",response_model=ResponseAdapter)

async def register_commissions_cla(
    request: Optional[RegisterCommissionRequest]=None, 
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
):
    try:
        # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("register","post",request)

        data:ICommissionCaseApplication = get_dependency(ICommissionCaseApplication)
        response:ResponseAdapter = await data.register_commission(channelIdentification, messageIdentification, request)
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

@CommissionController.patch("/external-transfers/update",response_model=ResponseAdapter)

async def update_commissions_cla(
    request: Optional[UpdateCommissionRequest]=None, 
    commissionCode: Optional[str] = None,
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
):
    try:
        # # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("client","get",{})
        data:ICommissionCaseApplication = get_dependency(ICommissionCaseApplication)
        response:ResponseAdapter = await data.update_commission(channelIdentification, messageIdentification, commissionCode, request)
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

@CommissionController.get("/external-transfers/retrieve",response_model=ResponseAdapter)

async def retrieve_commissions_cla(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    transactionReference: Optional[int] = None, 
    transactionChannelReference: Optional[int] = None, 
    identificationOrContactInformation: Optional[int] = None, 
    interplazaTransactionIndicator: Optional[bool] = None, 
    financialInstitutionIdentification: Optional[str] = None
):

    try:
        # # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("client","get",{})


        data:ICommissionCaseApplication = get_dependency(ICommissionCaseApplication)

        response:ResponseAdapter = await data.retrieve_commission(channelIdentification,messageIdentification,transactionReference,transactionChannelReference,identificationOrContactInformation,interplazaTransactionIndicator,financialInstitutionIdentification)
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