import asyncio
from datetime import datetime
import json
import textwrap
from Core.Domain.Commons.DependencyContainer import get_dependency
from typing import Optional

from Core.Domain.Commons.MessageException import MessageException
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Application.Adapters.MailServiceAdapter import MailServiceRequestAdapter
from TransferOrder.Application.Helpers.CreateOrdenHelper import CreateOrdenHelper
from TransferOrder.Application.Helpers.GetTransferDataHelper import GetTransferDataHelper
from TransferOrder.Application.Helpers.MailSenderHelper import MailSenderHelper
from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Application.Usecases.TransferOrderCaseSettings import TransferOrderCaseSettings
from TransferOrder.Domain.Entity.CreateTransferOrder.ConceptDetailsEntity import ConceptDetailsEntity
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity
from TransferOrder.Domain.Entity.LoggerEmitterEntity import LoggerEmitterMailDataEntity
from TransferOrder.Domain.Interfaces.IClaClientesQueryInfrastructure import IClaClientesQueryInfrastructure
from TransferOrder.Domain.Interfaces.IMailServiceInfrastructure import IMailServiceInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentExecutionServiceFeeQueryInfrasctucture import IPaymentExecutionServiceFeeQueryInfrasctucture
from TransferOrder.Domain.Interfaces.IPaymentInitiationSCommandInfrastructure import IPaymentInitiationSCommandInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderCommandInfrastructure import IPaymentOrderCommandInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureExternalTransfersRiskAssesment import IPaymentOrderProcedureExternalTransfersRiskAssesment
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication as IMainLoggerApplication

from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper

from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepRequestEntity import ContactSweepRequestEntity
from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity
from TransferOrder.Domain.Entity.ContactSweepEvaluate.ContactSweepResponseEntity import ContactSweepResponseEntity
from TransferOrder.Domain.Entity.GetDataTransferEntity import GetDataTransferEntity

from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderResponse import Balance, Commission, CommissionAmount, CreateExternalTransfersResponse, CreateTransferOrderResponse, MoneyTransferInstruction, MoneyTransferInstructionAmount, MoneyTransferTransaction, MoneyTransferTransactionAmount

from TransferOrder.Domain.Entity.GetOrderData.GetOrderDataResponseEntity import GetOrderDataResponseEntity, RetrieveExternalTransfersResponse, Creditor, CreditorAgent, Debtor, PartyIdentification, Account, PhoneAddress, BankOperation, Location, FinancialInstitution, PersonName, BankAccount, AccountType as AccountTypeConsulta

class TransferOrderCase(ITransferOrderCaseApplication):
    def __init__(self):
        self.__transfer_repo:ITransferOrderInfrastructure = get_dependency(ITransferOrderInfrastructure)
        self.__mongo_command: ILoggerApplication = get_dependency(ILoggerApplication)
        self.__call_mail_service: IMailServiceInfrastructure = get_dependency(IMailServiceInfrastructure)
        self.__mail_sender_helper = MailSenderHelper()
        self.__common_helper = CreateOrdenHelper()
        self.__get_transfer_data_helper = GetTransferDataHelper()
        self.__easy_response= EasyResponseHelper()
        
        self.__call_cla_clientes_query: HttpResponseEntity = get_dependency(IClaClientesQueryInfrastructure)
        self.__call_payment_initiation_command: HttpResponseEntity = get_dependency(IPaymentInitiationSCommandInfrastructure)
        self.__mongo_main_logger: IMainLoggerApplication = get_dependency(IMainLoggerApplication)
        self.__call_payment_execution_service_fee_query: HttpResponseEntity = get_dependency(IPaymentExecutionServiceFeeQueryInfrasctucture)
        self.__call_payment_order_command: HttpResponseEntity = get_dependency(IPaymentOrderCommandInfrastructure)
        self.__call_external_transfers_risk_assesment: IPaymentOrderProcedureExternalTransfersRiskAssesment = get_dependency(IPaymentOrderProcedureExternalTransfersRiskAssesment)

    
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
        
        datos_vacios = request_data.validate_empty_fields()
        
        if datos_vacios:
            return GetOrderDataResponseEntity(
                RetrieveExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Los siguientes campos no pueden ir vacíos: {datos_vacios}"
                )]
            )
            
        consulta_cliente_data: HttpResponseEntity = await self.__call_cla_clientes_query.get_client_data(request_data.typeOfIdentification, request_data.identityCardNumber)
            
        if isinstance(consulta_cliente_data.Content.get("data"), dict) and not consulta_cliente_data.Content["data"] or consulta_cliente_data.Content.get('errors'):
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6001",
                message=MessageException.getErrorByCode(6001, request_data.identityCardNumber)
            )])
        
        consulta_cliente_formatted = self.__get_transfer_data_helper.ReplaceEmptyStringsWithNulls(consulta_cliente_data.Content.get('data'))
        canal_operacion = self.__common_helper.convertirModalidadACanalCLA(request_data.identificationOrContactInformation)
        datos_debtor = consulta_cliente_formatted
        tipo_persona = self.__common_helper.ConvertPersonTypeIdToString(request_data.personTypeIdentifier)
        if tipo_persona == None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6002",
                message=MessageException.getErrorByCode(6002)
            )])
            
        mobile_cci = self.__common_helper.FormatCreditorMobileNumberAndCCI(request_data.identificationOrContactInformation,request_data.financialInstitutionIdentification,request_data.identificationOrContactValue)
        
        if mobile_cci == None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6003",
                message=MessageException.getErrorByCode(6003)
            )])
        
        debtor_natural_full_name = f"{datos_debtor.get('cApellPaterno','')} {datos_debtor.get('cApellMaterno','')} {self.__common_helper.validarSegundoNombreExiste(datos_debtor.get('cPrimerNombre',''), datos_debtor.get('cSegundoNombre',''))}"
        debtor_legal_full_name = f"{datos_debtor.get('cNombreRepresentante','')}"
        debtor_address = self.__common_helper.RemoveAccents(datos_debtor.get('cDireccionDomicilio', ''))
        debtor_nombre = self.__common_helper.SetDebtorName(request_data.typeOfIdentification,debtor_natural_full_name,debtor_legal_full_name)
        debtor_address_formatted = self.__common_helper.AcortarDireccion(debtor_address) 
        
        debtor_full_nombre = debtor_nombre.replace("None","").strip()
        if debtor_full_nombre == None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6004",
                message=MessageException.getErrorByCode(6004)
            )])
            
        consulta_transf_data: HttpResponseEntity = await self.__call_payment_initiation_command.payment_initiation_retrieve(
            channelIdentification=request_data.channelIdentification, 
            messageIdentification=request_data.cceTrace, 
            request_data=self.__get_transfer_data_helper.prepare_payment_initiation_retrieve_request_data(
                TransferOrderCaseSettings.CLA_BCR_ENTITY_CODE.value,
                debtor_full_nombre,
                tipo_persona,
                request_data,
                debtor_address_formatted,
                mobile_cci,
                canal_operacion
            ))
        
        if 'errors' in consulta_transf_data.Content:
            errors = [GlobalErrorAdapter(status_code=error.get('status_code',''), message=error.get('message','')) for error in consulta_transf_data.Content.get('errors')]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        consulta_response = consulta_transf_data.Content["RetrieveExternalTransfersResponse"]
        agencia_creditor = consulta_response["Creditor"]["Account"]["CCIIdentification"][3:6] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
        codigo_entidad_destino = consulta_response["Creditor"]["Account"]["CCIIdentification"][:3]
        
        creditor = Creditor(
            PartyIdentification=PartyIdentification(
                IdentificationNumber=str(consulta_response["Creditor"]["PartyIdentification"]["Identification"]) if consulta_response["Creditor"]["PartyIdentification"]["Identification"] is not None else "99999999",
                Name=consulta_response["Creditor"]["PartyIdentification"]["Name"] if consulta_response["Creditor"]["PartyIdentification"]["Name"] is not None else None 
            ),
            Account=Account(
                CCIIdentification=consulta_response["Creditor"]["Account"]["CCIIdentification"] if consulta_response["Creditor"]["Account"]["CCIIdentification"] is not None else None
            ),
            PhoneAddress=PhoneAddress(
                MobileNumber=consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] if consulta_response["Creditor"]["PhoneAddress"]["MobileNumber"] is None else None
            ),
            BankOperation=BankOperation(
                CustomerIndicator= True if consulta_response["Transaction"]["SameCustomerFlag"] == 'M' else False
            )
        )
        
        creditor_agent = CreditorAgent(
            Location=Location(
                LocationCode=agencia_creditor if agencia_creditor is not None else None
            ),
            FinancialInstitution=FinancialInstitution(
                Identification=codigo_entidad_destino
            )
        )
        
        debtor = Debtor(
            PersonName=PersonName(
                FullName=debtor_full_nombre
            ),
            BankAccounts=[
                BankAccount(
                    AccountIdentification=str(item["AccountIdentification"]),
                    AccountType=AccountTypeConsulta(
                        AccountTypeValue=item["AccountType"]["AccountTypeValue"],
                        AccountTypeIdentifier=item["AccountType"]["AccountTypeIdentifier"]
                    ),
                    CCIIdentification=str(item["CCIIdentification"]),
                    ProductIdentification=int(item["ProductIdentification"])
                ) for item in consulta_response["Debtor"]["BankAccounts"]
            ]
        )
        
        return self.__easy_response.EasySuccessRespond(GetOrderDataResponseEntity(
            RetrieveExternalTransfersResponse=RetrieveExternalTransfersResponse(
                InstructionIdentification=consulta_response["Transaction"]["InstructionIdentification"],
                Creditor=creditor,
                CreditorAgent=creditor_agent,
                Debtor=debtor
            ),
            errors=None
        ).dict())
    
    async def create_transfer_order(self, channelIdentification:str, messageIdentification: str, request:CreateTransferOrderRequest) -> ResponseAdapter:
        
        datos_vacios = request.validate_empty_fields()
        
        if datos_vacios:
            return CreateTransferOrderResponse(
                CreateExternalTransfersResponse=None,
                errors=[FieldErrorEntity(
                    status_code="400",
                    message=f"Los siguientes campos no pueden ir vacíos"
                )]
            )
        
        request_data = request.CreateExternalTransfers
        
        consulta_request_data = await self.__mongo_main_logger.get_log_by_instructionId(str(messageIdentification))
        
        if consulta_request_data is None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6005",
                message=MessageException.getErrorByCode(6005)
            )])
            
        json_consulta_request = json.loads(consulta_request_data.get('cJsonRequest'))

        try:
            consulta_transf_data = await self.__mongo_command.get_log(messageIdentification)
            consulta_transf_to_json_request = json.loads(consulta_transf_data.cJsonRequest)
            json_consulta_transf_request = consulta_transf_to_json_request.get('RetrieveExternalTransfers')
            consulta_transf_to_json_response = json.loads(consulta_transf_data.cJsonResponse)
            json_consulta_transf_response = consulta_transf_to_json_response.get('RetrieveExternalTransfersResponse')
        
        except Exception as ex:
            print(f"Error en consulta de log por messageIdentification :: {ex}")
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6006",
                message=MessageException.getErrorByCode(6006)
            )])
            
        if not self.__common_helper.ValidateDebtorCCI(json_consulta_transf_response.get('Debtor',{}).get('BankAccounts',''), request_data.Debtor.Account.CCIIdentification):
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6007",
                message=MessageException.getErrorByCode(6007)
            )])
            
        if consulta_transf_to_json_request.get("Transaction", {}).get("Channel", {}).get("ChannelReference", "") == "52" and consulta_transf_to_json_request.get("Transaction", {}).get("CurrencyDetails", {}).get("CurrencyInternalIdentifier", "") == "2":
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6008",
                message=MessageException.getErrorByCode(6008)
            )])
        
        debtor_account = self.__common_helper.GetAccountByCCI(json_consulta_transf_response.get('Debtor',{}).get('BankAccounts',''), request_data.Debtor.Account.CCIIdentification)
        
        id_cuenta_debtor = debtor_account.CCIIdentification[6:-2].lstrip('0')
        creditor_cci = json_consulta_transf_response["Creditor"]["Account"]["CCIIdentification"]
        creditor_entidad_destino = creditor_cci[:3]
        creditor_agencia_apertura = creditor_cci[3:6]
        
        person_type = self.__common_helper.SetPersonType(consulta_transf_to_json_request.get('RetrieveExternalTransfers',{}).get('Debtor',{}).get('PersonIdentification',{}).get('PersonType', None))
        if person_type is None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6009",
                message=MessageException.getErrorByCode(6009)
            )])
            
        channel_data = self.__common_helper.GetChannelNameById(channelIdentification)
        
        cce_channel = self.__common_helper.ConvertModalityToCCEChannel(json_consulta_request["identificationOrContactInformation"])
        if cce_channel == None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6010",
                message=MessageException.getErrorByCode(6010)
            )])
            
        moneda_data = self.__common_helper.GetCurrencyDetailsById(request_data.CurrencyInternalIdentifier)
        if moneda_data is None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6011",
                message=MessageException.getErrorByCode(6011)
            )])
            
        self.__common_helper.prepare_external_fees_request_body
        
        try:
            comision_data: HttpResponseEntity = await self.__call_payment_execution_service_fee_query.external_fees_execute(
                channelIdentification=channelIdentification,
                messageIdentification=messageIdentification,
                request_data=self.__common_helper.prepare_external_fees_request_body(
                    id_cuenta_debtor,
                    debtor_account,
                    person_type,
                    request_data,
                    channel_data,
                    moneda_data,
                    creditor_agencia_apertura,
                    creditor_entidad_destino,
                    json_consulta_request
                )
            )
            
            if 'errors' in comision_data.Content:
                errors = [GlobalErrorAdapter(status_code=error.get('status_code',''), message=error.get('message','')) for error in comision_data.Content.get('errors')]
                return self.__easy_response.EasyListErrorRespond(errors)
            
        except Exception as ex:
            print(f"Error al calcular comision :: {str(ex)}")
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6012",
                message=MessageException.getErrorByCode(6012)
            )])
            
        concept_details:ConceptDetailsEntity = self.__common_helper.GetCreditorEntityCommissions(comision_data.Content["ExecuteExternalTransfersResponse"]["ConceptDetails"])
        if concept_details.cce_commission == None:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6013",
                message=MessageException.getErrorByCode(6013)
            )])
            
        plaza_definition = self.__common_helper.ConvertNameToCode(concept_details.cce_commission)
        concept_details.model_dump(exclude_none=True)
        flag_mismo_cliente = json_consulta_transf_response["Transaction"]["SameCustomerFlag"]
        accrued_fee_amount = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["AccruedFeeAmount"]),2)
        cce_commission_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["CreditorAgent"]["Commission"]["Amount"]["Value"]),2)
        cla_commission_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["DebtorAgent"]["Commission"]["Amount"]["Value"]),2)
        itf_value = round(float(comision_data.Content["ExecuteExternalTransfersResponse"]["TransactionTax"]),2)
        
        if flag_mismo_cliente == "M":
            itf_value = 0.00
            
        monto_total_debitado_cliente = round(float(itf_value + round(float(request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value),2) + accrued_fee_amount),2)
        if monto_total_debitado_cliente != request_data.Transaction.Amount.Value:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6014",
                message=MessageException.getErrorByCode(6014)
            )])
            
        if (round(float(accrued_fee_amount + itf_value),2)) != round(float(request_data.Transaction.Commission.Amount.Value),2):
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6015",
                message=MessageException.getErrorByCode(6015)
            )])
            
        cce_commission_id = self.__common_helper.ExtractCCECommissionId(concept_details)
        cla_commission_id = self.__common_helper.ExtractCLACommissionId(concept_details)
        itf_id = self.__common_helper.ExtractItfId(concept_details)
        
        concept_details_list = self.__common_helper.PopulateCommissionEntity(concept_details,itf_value,cce_commission_value,cla_commission_value)
        valor_comision_cce = next((item['Commission']['Amount']['Value'] for item in concept_details_list if item['ConceptTypeIdentifier'] == int(cce_commission_id)),None)
        
        if not all (c in "0123456789abcdefABCDEF" for c in json_consulta_request["messageIdentification"]):
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6016",
                message=MessageException.getErrorByCode(6016)
            )])
            
        trace_encoded = self.__common_helper.ConvertToNumericStringTrace(json_consulta_request["messageIdentification"])
        
        try:
            operation = self.__common_helper.prepare_create_transfer_request_body(
                    request_data,
                    trace_encoded,
                    json_consulta_transf_response,
                    plaza_definition,
                    flag_mismo_cliente,
                    cce_channel,
                    concept_details_list,
                    moneda_data,
                    concept_details,
                    creditor_entidad_destino,
                    json_consulta_transf_request,
                    valor_comision_cce,
                    creditor_cci,
                    TransferOrderCaseSettings.CLA_BCR_ENTITY_CODE.value
                )
            
            if channelIdentification == "11":
                fraud_response = await self.__call_external_transfers_risk_assesment.evaluate_risk(
                    channel_identification=channelIdentification,
                    message_identification=messageIdentification,
                    request_body= operation,
                    device=request.CreateExternalTransfers.Device
                )

                # Evaluar respuesta de Ceptinel
                if fraud_response.statusCode == 200 and fraud_response.data:
                    fraud_indicator = fraud_response.data.get('EvaluationTransactionResponse', {}).get('FraudIndicator', {})
                    fraud_detected = fraud_indicator.get('FraudDetected', False)
                    recommended_action = fraud_indicator.get('RecommendedAction', 'ALLOW')

                    if fraud_detected or recommended_action == "BLOCK":
                        return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                            status_code="6020",
                            message=MessageException.getErrorByCode(6020)
                        )])

            generar_orden_response: HttpResponseEntity = await self.__call_payment_order_command.payment_transfer_create(
                channelIdentification=channelIdentification,
                messageIdentification=json_consulta_request["cceTrace"],
                request_data= operation
            )
            
            if 'errors' in generar_orden_response.Content:
                errors = [GlobalErrorAdapter(status_code=error.get('status_code',''), message=error.get('message','')) for error in generar_orden_response.Content.get('errors')]
                return self.__easy_response.EasyListErrorRespond(errors)
        
        except Exception as ex:
            return self.__easy_response.EasyListErrorRespond([GlobalErrorAdapter(
                status_code="6017",
                message=MessageException.getErrorByCode(6017)
            )])
            
        orden_generada_res = generar_orden_response.Content["CreateExternalTransfersResponse"]
        response_date = orden_generada_res["Transaction"]["ResponseDate"]
        response_time = orden_generada_res["Transaction"]["ResponseTime"]
        datetime_str = f"{response_date} {response_time}"
        datetime_obj = datetime.strptime(datetime_str, "%m/%d/%Y %H:%M:%S.%f")
        formatted_datetime = datetime_obj.strftime("%Y-%m-%dT%H:%M:%SZ")

        try:
            if generar_orden_response.Content.get('CreateExternalTransfersResponse',{}).get('Transaction',{}).get('ResponseCode',None) == 'T97':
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
                                            <td>{generar_orden_response.Content.get('CreateExternalTransfersResponse',{}).get('Transaction',{}).get('InstructionIdentification',None)}</td>
                                            <td>{mail_data.reference_transaction_id}</td>
                                            <td>{formatted_datetime}</td>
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
        
        account_balance = [Balance(
            BalanceType=item["BalanceType"],
            BalanceAmount=item["BalanceAmount"]
        ) for item in orden_generada_res["AccountBalances"]]
        
        money_transf_instruction = MoneyTransferInstruction(
            MoneyTransferInstructionAmount=MoneyTransferInstructionAmount(
                Value=monto_total_debitado_cliente
            ),
            Commission=Commission(
                Amount=CommissionAmount(
                    Value=accrued_fee_amount
                )
            ),
            TransactionTax=itf_value
        )
        
        money_transfer_transaction = MoneyTransferTransaction(
            MoneyTransferTransactionAmount=MoneyTransferTransactionAmount(
                Value=request_data.MoneyTransferInstruction.MoneyTransferInstructionAmount.Value
            )
        )
        
        response_data = CreateExternalTransfersResponse(
            ResponseCode=orden_generada_res["Transaction"]["ResponseCode"],
            InstructionIdentification=orden_generada_res.get('Transaction').get('InstructionIdentification'),
            TransactionDateTime=formatted_datetime if formatted_datetime is not None else "",
            AccountBalances=account_balance,
            MoneyTransferInstruction=money_transf_instruction,
            MoneyTransferTransaction=money_transfer_transaction
        )
        
        return self.__easy_response.EasySuccessRespond(CreateTransferOrderResponse(
            CreateExternalTransfersResponse=response_data,
            errors=None
        ).dict())