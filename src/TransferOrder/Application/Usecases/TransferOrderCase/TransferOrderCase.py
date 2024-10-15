import textwrap
from Core.Domain.Commons.DependencyContainer import get_dependency
from typing import Optional

from TransferOrder.Application.Adapters.MailServiceAdapter import MailServiceRequestAdapter
from TransferOrder.Application.Helpers.MailSenderHelper import MailSenderHelper
from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Application.Usecases.TransferOrderCaseSettings import TransferOrderCaseSettings
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterMailDataEntity
from TransferOrder.Domain.Interfaces.IMailServiceInfrastructure import IMailServiceInfrastructure
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure

from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import CreateTransferOrderResponse

class TransferOrderCase(ITransferOrderCaseApplication):
    def __init__(self):
        self.__transfer_repo:ITransferOrderInfrastructure = get_dependency(ITransferOrderInfrastructure)
        self.__mongo_command: ILoggerApplication = get_dependency(ILoggerApplication)
        self.__call_mail_service: IMailServiceInfrastructure = get_dependency(IMailServiceInfrastructure)
        self.__mail_sender_helper = MailSenderHelper()
        self.__easy_response= EasyResponseHelper()
    
    async def contact_sweep_evaluate(self, channelIdentification:Optional[str], messageIdentification:Optional[str], request:Optional[ContactSweepRequestEntity]) -> ResponseAdapter:
        
        try:
            result:ContactSweepResponseEntity = await self.__transfer_repo.contact_sweep_evaluate(channelIdentification, messageIdentification, request)
        except Exception as ex:
            raise Exception(f"Error al consultar el barrido :: {repr(ex)}")
        
        if result.EvaluateContactSweepResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def get_transfer_order_data(self, request_data:Optional[GetDataTransferEntity]) -> ResponseAdapter:
        
        try:
            result:GetOrderDataResponseEntity = await self.__transfer_repo.get_transfer_order_data(request_data)
        except Exception as ex:
            raise Exception(f"Error general interno :: {str(ex)}")

        if result.RetrieveExternalTransfersResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> ResponseAdapter:
        
        try:
            result:CreateTransferOrderResponse = await self.__transfer_repo.create_transfer_order(channelIdentification,messageIdentification,request)
        except Exception as ex:
            raise Exception(f"Error general interno {str(ex)}")

        if result.CreateExternalTransfersResponse is not None:
            if result.CreateExternalTransfersResponse.ResponseCode == "T97":
                try:
                    mail_data: LoggerEmitterMailDataEntity = await self.__mongo_command.get_user_email_by_user_id(request.CreateExternalTransfers.PartyReference.Identification)
                    recipients = mail_data.corebank_user_email
                    extra_recipients = TransferOrderCaseSettings.PENDING_ORDER_NOTIFICATION_EMAIL_RECIPIENTS.value
                    
                    table_html = textwrap.dedent(f"""
                                    <table class="table">
                                        <thead>
                                            <tr>
                                                <th>ID</th>
                                                <th>Reference Transaction ID</th>
                                                <th>Fecha</th>
                                                <th>Estado</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr>
                                                <td>{result.CreateExternalTransfersResponse.InstructionIdentification}</td>
                                                <td>{mail_data.reference_transaction_id}</td>
                                                <td>{result.CreateExternalTransfersResponse.TransactionDateTime}</td>
                                                <td>PENDIENTE</td>
                                            </tr>
                                        </tbody>
                                    </table>
                                """).replace('\n', '')
                    html_template = self.__mail_sender_helper.format_html_mail_body("Transferencia Interbancaria Pendiente", "Orden de transferencia pendiente de respuesta", table_html)
                    
                    if extra_recipients:
                        recipients += ',' + extra_recipients
                    await self.__call_mail_service.send_mail(body=MailServiceRequestAdapter(
                        cRemitente=TransferOrderCaseSettings.PENDING_ORDER_NOTIFICATION_SENDER_EMAIL.value,
                        cReceptor=recipients,
                        cAsunto=TransferOrderCaseSettings.PENDING_ORDER_NOTIFICATION_SUBJECT.value,
                        cMensaje=html_template
                    ))
                    print(f"Correo enviado a: {recipients}")
                except Exception as ex:
                    print(f"Error al enviar correo {str(ex)}")
                    
            return self.__easy_response.EasySuccessRespond(result.dict())

        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()