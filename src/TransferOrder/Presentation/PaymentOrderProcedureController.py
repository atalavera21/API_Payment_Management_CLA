from TransferOrder.Application.Interfaces.IPaymentOrderProcedureApplication import IPaymentOrderProcedureApplication
from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity
from TransferOrder.Application.Adapters.InitiateProcedurePaymentsAdapter import InitiateProcedurePaymentsRequestAdapter, InitiateProcedurePaymentsResponseAdapter

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Adapters.ResponseBianAdapter import ResponseBianAdapter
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
PaymentOrderProcedureController = APIRouter(tags=["BQ - PaymentOrderProcedure"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)
Logger.setLevel(logging.ERROR)

@PaymentOrderProcedureController.get("/payment-order-procedure/{paymentorderprocedureid}/retrieve",response_model=ResponseAdapter)
async def get_data_transf(
    paymentorderprocedureid: str,
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None)
):   

    try:
        # Save Data for tracking
        tracker:ILoggerApplication = get_dependency(ILoggerApplication)
        id_tracker = await tracker.open_log(f"/payment-order-procedure/{paymentorderprocedureid}/retrieve","get",json.dumps({"paymentorderprocedureid": paymentorderprocedureid}))

        data:IPaymentOrderProcedureApplication = get_dependency(IPaymentOrderProcedureApplication)
        response:ResponseAdapter = await data.get_order_data(channelIdentification,messageIdentification,payment_order_procedure_id=paymentorderprocedureid)
        await tracker.close_log(id_tracker, json.dumps(response.data if response.data else response.dict()), None)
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
        
@PaymentOrderProcedureController.post("/payment-order-procedure/payments/initiate", response_model=InitiateProcedurePaymentsResponseAdapter)
async def payments_initiate(
    channelIdentification: Optional[str] = Header(None),
    messageIdentification: Optional[str] = Header(None),
    InitiateProcedurePaymentsRequest: Optional[InitiateProcedurePaymentsRequestAdapter] = Body(None)
):
    try:
        payment_order :IPaymentOrderProcedureApplication = get_dependency(IPaymentOrderProcedureApplication)
        response: ResponseBianAdapter = await payment_order.payments_initiate(channelIdentification, messageIdentification, InitiateProcedurePaymentsRequest)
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
    pass