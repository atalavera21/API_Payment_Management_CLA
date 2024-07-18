from ContactSweep.Domain.Entity.ContactSweepRequest import ContactSweepRequest
from ContactSweep.Domain.Entity.RetrieveContactSweepResponse import RetrieveContactSweepResponse
from ContactSweep.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication

from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter, Header, Query, Body
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
import traceback
import logging
from typing import Optional

EasyResponse = EasyResponseHelper()
ContactSweepController = APIRouter(tags=["BQ - ContactSweep"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)

@ContactSweepController.get("/contact-sweep/retrieve",response_model=ResponseAdapter)

async def get_data_transf(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    request: ContactSweepRequest = None,
):   

    try:
        # # Save Data for tracking
        # tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        # id_tracker = tracker.open_log("client","get",{})

        data:IContactSweepCaseApplication = get_dependency(IContactSweepCaseApplication)
        response:ResponseAdapter = await data.retrieve_contactsweep_data(channelIdentification, messageIdentification,request)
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
