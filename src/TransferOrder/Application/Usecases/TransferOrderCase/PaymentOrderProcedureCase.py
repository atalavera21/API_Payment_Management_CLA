from Core.Domain.Commons.DependencyContainer import get_dependency
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from TransferOrder.Application.Interfaces.IPaymentOrderProcedureApplication import IPaymentOrderProcedureApplication
from TransferOrder.Domain.Entity.PaymentOrderProcedure.PaymentOrderProcedureRetrieveResponseEntity import PaymentOrderProcedureRetrieveResponseEntity
from TransferOrder.Application.Adapters.InitiateProcedurePaymentsAdapter import *
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInfrastructure import IPaymentOrderProcedureInfrastructure
from TransferOrder.Domain.Interfaces.ISavingAccountInfrastructure import ISavingAccountInfrastructure
from TransferOrder.Domain.Entity.SavingAccount.EvaluateAuthorizationRulesRequestEntity import EvaluateAuthorizationRulesRequestEntity, EvaluateAuthorizationRulesEntity, AccountEntity, AccountIdentificationEntity, IdentifierValueEntity
from TransferOrder.Domain.Entity.ClaPagos.ClaPagosEntity import ClaPagosEntity
from TransferOrder.Domain.Entity.PaymentOrderProcedure.InitiateProcedurePaymentsRequestEntity import *
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedurePaymentsInfrastructure import IPaymentOrderProcedurePaymentsInfrastructure
from TransferOrder.Domain.Interfaces.IClaPagosInfrastructure import IClaPagosInfrastructure
from Core.Application.Helpers.EasyBianResponseHelper import EasyBianResponseHelper
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Domain.Commons.MessageException import MessageException
from TransferOrder.Application.Usecases.TransferOrderCase.TransferOrderSettings import TransferOrderSettings
import logging

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)
Logger.setLevel(logging.ERROR)

class PaymentOrderProcedureCase(IPaymentOrderProcedureApplication):
    def __init__(self):
        self.__call_payment_order_procedure: IPaymentOrderProcedureInfrastructure = get_dependency(IPaymentOrderProcedureInfrastructure)
        self.__call_payment_order_procedure_payments: IPaymentOrderProcedurePaymentsInfrastructure = get_dependency(IPaymentOrderProcedurePaymentsInfrastructure)
        self.__call_saving_account: ISavingAccountInfrastructure = get_dependency(ISavingAccountInfrastructure)
        self.__call_cla_pagos: IClaPagosInfrastructure = get_dependency(IClaPagosInfrastructure)
        self.__easy_bian_response = EasyBianResponseHelper()
        self.__easy_response= EasyResponseHelper()

    async def get_order_data(self, channelIdentification:str, messageIdentification:str, payment_order_procedure_id:str) -> ResponseAdapter:
        
        try:
            result: PaymentOrderProcedureRetrieveResponseEntity = await self.__call_payment_order_procedure.payment_order_procedure_retrieve(channelIdentification,messageIdentification,payment_order_procedure_id)
        except Exception as ex:
            raise Exception(f"Error al consultar los datos de orden :: {repr(ex)}")
        
        if result.RetrievePaymentOrderProcedureResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def payments_initiate(self, channelIdentification: str, messageIdentification: str, body: InitiateProcedurePaymentsRequestAdapter) -> InitiateProcedurePaymentsResponseAdapter:
        
        pagos = ClaPagosEntity(
            accountNumber=str(body.InitiateProcedurePayments.LoanDetails.Account.AccountIdentification),
            invoiceNumber=body.InitiateProcedurePayments.LoanDetails.InvoiceNumber,
            consultTrace=body.InitiateProcedurePayments.LoanDetails.ConsultTrace,
            paymentTrace=messageIdentification,
            paymentDate=body.InitiateProcedurePayments.LoanDetails.PaymentDate,
            paymentTime=body.InitiateProcedurePayments.LoanDetails.PaymentTime,
            convertedCommission=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.FeesAmount.Value,
            convertedTotalConceptAmount=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.ConceptAmount.Value,
            convertedDebtAmount=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.DebtAmount.Value,
            convertedTotalAmount=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.TotalAmount.Value,
            companyCode=TransferOrderSettings.PAYMENT_COMPANY_CODE.value,
            serviceCode=TransferOrderSettings.PAYMENT_SERVICE_CODE.value,
            agencyCode=TransferOrderSettings.PAYMENT_AGENCY_CODE.value,
            channelCode=TransferOrderSettings.PAYMENT_CHANNEL_CODE.value,
            terminalCode=TransferOrderSettings.PAYMENT_TERMINAL_CODE.value
        )
        
        payment_initiate_request = InitiateProcedurePaymentsRequestEntity(
            CreateProcedurePayments=InitiateProcedurePaymentsEntity(
                LoanDetails=LoanDetailsEntity(
                    LoanAccountIdentification=body.InitiateProcedurePayments.LoanDetails.Account.AccountIdentification,
                    ContactTraceIdentification=pagos.consultTrace,
                    PaymentTraceIdentification=pagos.paymentTrace,
                    TransactionNumberIdentification=body.InitiateProcedurePayments.LoanDetails.InvoiceNumber
                ),
                AccountHolders=[
                    AccountHolderEntity(
                        CustomerIdentificationNumber=a.CustomerIdentificationNumber, 
                        SignatureRequiredIndicator=a.SignatureRequiredIndicator, 
                        PayerIndicator=a.PayerIndicator
                    ) 
                    for a in body.InitiateProcedurePayments.AccountHolders
                ],
                FeesTransaction=[],
                Payer=PayerEntity(
                    AccountDetails=AccountDetailsEntity(
                        AccountIdentification=body.InitiateProcedurePayments.SavingAccount.AccountDetails.AccountIdentification
                    ),
                    CurrencyDetails=CurrencyDetailsEntity(
                        CurrencyInternalIdentifier=body.InitiateProcedurePayments.SavingAccount.CurrencyDetails.CurrencyInternalIdentifier
                    )
                ),
                PaymentTransactionAmount=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.TotalAmount.Value,
            )
        )
        
        evaluate_rule_saving_account : BaseResponseEntity = await self.__call_saving_account.evaluate_authorization_rules(
            channel_identification=channelIdentification,
            message_identification=messageIdentification,
            request_body=EvaluateAuthorizationRulesRequestEntity(
                EvaluateAuthorizationRules=EvaluateAuthorizationRulesEntity(
                    Account=AccountEntity(
                        AccountIdentification=AccountIdentificationEntity(
                            IdentifierValue=IdentifierValueEntity(
                                Value=body.InitiateProcedurePayments.SavingAccount.AccountDetails.AccountIdentification
                            )
                        )
                    )
                )
            )
        )
        
        if evaluate_rule_saving_account.statusCode != 200:
            Logger.error(f"savings-account-s/v1/authorization-rules/evaluate {evaluate_rule_saving_account.statusCode}")
            if evaluate_rule_saving_account.errors:
                return self.__easy_bian_response.easy_general_error_respond(InitiateProcedurePaymentsResponseAdapter, evaluate_rule_saving_account.errors, evaluate_rule_saving_account.statusCode)
            return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))
        
        if evaluate_rule_saving_account.data.get('CreateInternalTransfers', False) != True:
            Logger.error(f"Error {MessageException.getErrorByCode(6018, evaluate_rule_saving_account.data.get('ReasonCreateInternalTransfers', 'Unknown'))}")
            return self.__easy_bian_response.easy_error_respond("6018", MessageException.getErrorByCode(6018, evaluate_rule_saving_account.data.get('ReasonCreateInternalTransfers', 'Unknown')))
        
        clean_param = lambda x: str(x).replace('\n', '')
        
        validar_pagos: BaseResponseEntity = await self.__call_cla_pagos.payment_validation(body=pagos)
        if validar_pagos.statusCode != 200:
            Logger.error(f"{pagos.accountNumber}: payment-services/1.0/create/payment-validation {validar_pagos.statusCode}")
            Logger.error(f"{pagos.accountNumber}: request: {clean_param(pagos.model_dump())} response: {validar_pagos.data}")
            Logger.error(f"{pagos.accountNumber}: response: {clean_param(validar_pagos.data)}")
            if validar_pagos.errors:
                return self.__easy_bian_response.easy_general_error_respond(InitiateProcedurePaymentsResponseAdapter, validar_pagos.errors, validar_pagos.statusCode)
            else:
                return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))
        
        debit_cuenta: BaseResponseEntity = await self.__call_payment_order_procedure_payments.payments_initiate(
            channelIdentification=channelIdentification, 
            messageIdentification=messageIdentification,
            requestBody=payment_initiate_request
        )
        
        if debit_cuenta.statusCode != 200:
            Logger.error(f"{pagos.accountNumber}: payment-order-s/v1/procedure/payments/initiate {debit_cuenta.statusCode}")
            Logger.error(f"{pagos.accountNumber}: request: {clean_param(payment_initiate_request.model_dump())}")
            Logger.error(f"{pagos.accountNumber}: response: {clean_param(debit_cuenta.data)}")
            if debit_cuenta.errors:
                return self.__easy_bian_response.easy_general_error_respond(InitiateProcedurePaymentsResponseAdapter, debit_cuenta.errors, debit_cuenta.statusCode)
            else:
                return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))
        
        crear_pagos: BaseResponseEntity = await self.__call_cla_pagos.payment_create(body=pagos)
        if crear_pagos.statusCode != 200:
            Logger.error(f"{pagos.accountNumber}: payment-services/1.0/create/payment {crear_pagos.statusCode}")
            Logger.error(f"{pagos.accountNumber}: request: {clean_param(pagos.model_dump())}")
            Logger.error(f"{pagos.accountNumber}: response: {clean_param(crear_pagos.data)}")
            if crear_pagos.errors != None:
                return self.__easy_bian_response.easy_general_error_respond(InitiateProcedurePaymentsResponseAdapter, crear_pagos.errors, crear_pagos.statusCode)
            else:
                return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))
        
        accountBalances: List[AccountBalanceAdapter] = []
        
        accountBalances.extend(
            AccountBalanceAdapter(
                BalanceType=balance.get('BalanceType'),
                BalanceAmount=balance.get('BalanceAmount')
            )
            for balance in debit_cuenta.data.get('AccountBalances')
        )
        
        return self.__easy_bian_response.easy_success_respond(InitiateProcedurePaymentsResponseAdapter,
            InitiateProcedurePaymentsResAdapter(
                LoanAccount=AccountDetailsAdapter(
                    AccountIdentification=int(crear_pagos.data.get('accountNumber'))
                ),
                PersonName=PersonNameAdapter(
                    FullName=crear_pagos.data.get('customerName')
                ),
                LoanPaymentIdentification=debit_cuenta.data.get('LoanPaymentIdentification'),
                PaymentTransactionAmount=PaymentTransactionAmountAdapter(
                    FeesAmount=AmountAdapter(
                        Value=crear_pagos.data.get('convertedCommission')
                    ),
                    ConceptAmount=AmountAdapter(
                        Value=crear_pagos.data.get('convertedTotalConceptAmount')
                    ),
                    DebtAmount=AmountAdapter(
                        Value=crear_pagos.data.get('convertedDebtAmount')
                    ),
                    TotalAmount=AmountAdapter(
                        Value=crear_pagos.data.get('convertedTotalAmount')
                    )
                ),
                SavingAccountTransactionDetails=SavingAccountTransactionDetailsAdapter(
                    Account=AccountDetailsAdapter(
                        AccountIdentification=body.InitiateProcedurePayments.SavingAccount.AccountDetails.AccountIdentification
                    ),
                    AccountBalances=accountBalances,
                    TransactionAmount=AmountAdapter(
                        Value=debit_cuenta.data.get('MoneyTransferInstruction', {}).get('MoneyTransferInstructionAmount', {}).get('Value')
                    ),
                    TransactionOperationAmount=AmountAdapter(
                        Value=body.InitiateProcedurePayments.LoanDetails.PaymentTransactionAmount.TotalAmount.Value
                    ),
                    TransactionKardexID=debit_cuenta.data.get('MoneyTransferInstruction', {}).get('MoneyTransferInstructionKardexID'),
                    TransactionTax=debit_cuenta.data.get('MoneyTransferInstruction', {}).get('TransactionTax')
                )
            )
        )