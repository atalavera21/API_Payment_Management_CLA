from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import CreateInternalTransfersRequestAdapter, CreateInternalTransfersResponseAdapter
from TransferOrder.Application.Interfaces.IInternalTransfersCaseApplication import IInternalTransfersCaseApplication
from TransferOrder.Application.Adapters.ResponseBianAdapter import ResponseBianAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Header, Body
from fastapi.responses import JSONResponse
from typing import Optional
import traceback
import logging

EasyResponse = EasyResponseHelper()
InternalTransfersController = APIRouter(tags=["BQ - InternalTransfers"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)
Logger.setLevel(logging.ERROR)

@InternalTransfersController.post("/internal-transfers/create", response_model=CreateInternalTransfersResponseAdapter)
async def internal_transfers_create(
    channel_identification: Optional[str]=Header(alias="channelIdentification", default=None),
    message_identification: Optional[str]=Header(alias="messageIdentification", default=None),
    create_internal_transfers_request: Optional[CreateInternalTransfersRequestAdapter]=Body(...)
):
    try:
        internal_transfers :IInternalTransfersCaseApplication = get_dependency(IInternalTransfersCaseApplication)
        response: ResponseBianAdapter = await internal_transfers.create_internal_transfers(channel_identification=channel_identification, message_identification=message_identification, create_internal_transfers_request=create_internal_transfers_request)
        return JSONResponse(
            status_code=response.statusCode,
            content=jsonable_encoder(response, exclude_none=True)
        )
    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("99","Se ha producido un error inesperado, intente de nuevo mas tarde."))
        )