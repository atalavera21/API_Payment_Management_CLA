from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

from typing import Optional

import os

from TransferOrder.Domain.Entity.PaymentOrderProcedure.PaymentOrderProcedureRetrieveResponseEntity import AccountBalance, PaymentOrderProcedureRetrieveResponseEntity, RetrievePaymentOrderProcedureResponse, TransactionDetails
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInfrastructure import IPaymentOrderProcedureInfrastructure

class PaymentOrderProcedureCommand(IPaymentOrderProcedureInfrastructure):
    def __init__(self)->None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.__base_uri_transf = os.environ.get("URI_BASE_TRANSF", "").rstrip('/')
    
    async def payment_order_procedure_retrieve(self, channelIdentification:Optional[str], messageIdentification:Optional[str], payment_order_procedure_id:Optional[str])->PaymentOrderProcedureRetrieveResponseEntity:
        consulta_base_uri = os.environ.get("URI_TRANFS_ORDEN", "").strip('/')
        full_uri = f"{self.__base_uri_transf}/{consulta_base_uri}/procedure/{payment_order_procedure_id}/retrieve"
        
        self.__builder_api_client.http(full_uri)
        
        self.__builder_api_client.headers({
            "channelIdentification": channelIdentification,
            "messageIdentification": messageIdentification
        })
        
        try:
            result: HttpResponseEntity = await self.__builder_api_client.get()
        except Exception as ex:
            raise Exception(f"Error al consultar servidor :: {str(ex)}")
        
        if "errors" in result.Content:
            error_list = result.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]
            return PaymentOrderProcedureRetrieveResponseEntity(RetrievePaymentOrderProcedureResponse=None, errors=field_error_entities)
        
        data = result.Content["RetrieveProcedureResponse"]
        
        data_response = RetrievePaymentOrderProcedureResponse(
            KardexPaymentOrderIdentification=data.get('KardexPaymentOrderIdentification'),
            AccountBalances=[AccountBalance(**balance) for balance in data.get('AccountBalances', [])] if data.get('AccountBalances') else None,
            Transaction=TransactionDetails(**data.get('Transaction')) if data.get('Transaction') else None
        )
        
        return PaymentOrderProcedureRetrieveResponseEntity(
            RetrievePaymentOrderProcedureResponse = data_response,
            errors=None
        )
    
        