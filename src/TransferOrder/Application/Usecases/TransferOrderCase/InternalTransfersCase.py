from TransferOrder.Domain.Entity.SavingAccount.EvaluateAuthorizationRulesRequestEntity import EvaluateAuthorizationRulesRequestEntity, EvaluateAuthorizationRulesEntity, AccountEntity, AccountIdentificationEntity, IdentifierValueEntity
from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import CreateInternalTransfersRequestAdapter, CreateInternalTransfersResponseAdapter, CreateInternalTransfersRes, AccountBalanceAdapter, MoneyTransferInstructionAdapter, MoneyTransferInstructionAmountAdapter, CommissionAdapter, CommissionAmountAdapter, MoneyTransferTransactionAdapter, MoneyTransferTransactionAmountAdapter
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersInfrastructure import IPaymentOrderProcedureInternalTransfersInfrastructure
from TransferOrder.Application.Interfaces.IInternalTransfersCaseApplication import IInternalTransfersCaseApplication
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersRiskAssesment import IPaymentOrderProcedureInternalTransfersRiskAssesment
from TransferOrder.Domain.Interfaces.ISavingAccountInfrastructure import ISavingAccountInfrastructure
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity
from Core.Application.Helpers.EasyBianResponseHelper import EasyBianResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Commons.MessageException import MessageException
import logging
import asyncio
from TransferOrder.Application.Mappers.DeviceMapper import DeviceMapper

from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import *

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)
Logger.setLevel(logging.ERROR)

class InternalTransfersCase(IInternalTransfersCaseApplication):
    def __init__(self):
        self.__call_payment_order_internal_transfers: IPaymentOrderProcedureInternalTransfersInfrastructure = get_dependency(IPaymentOrderProcedureInternalTransfersInfrastructure)
        self.__call_saving_account: ISavingAccountInfrastructure = get_dependency(ISavingAccountInfrastructure)
        self.__easy_bian_response = EasyBianResponseHelper()
        self.__call_internal_transfers_risk_assesment: IPaymentOrderProcedureInternalTransfersRiskAssesment = get_dependency(IPaymentOrderProcedureInternalTransfersRiskAssesment)

        
    async def create_internal_transfers(self, channel_identification: str, message_identification: str, create_internal_transfers_request: CreateInternalTransfersRequestAdapter) -> CreateInternalTransfersResponseAdapter:
        evaluate_rules_payer, evaluate_rules_payee = await asyncio.gather(
            self.__call_saving_account.evaluate_authorization_rules(
                channel_identification=channel_identification,
                message_identification=message_identification,
                request_body=EvaluateAuthorizationRulesRequestEntity(
                    EvaluateAuthorizationRules=EvaluateAuthorizationRulesEntity(
                        Account=AccountEntity(
                            AccountIdentification=AccountIdentificationEntity(
                                IdentifierValue=IdentifierValueEntity(
                                    Value=create_internal_transfers_request.CreateInternalTransfers.Payer.AccountDetails.AccountIdentification
                                )
                            )
                        )
                    )
                )
            ),
            self.__call_saving_account.evaluate_authorization_rules(
                channel_identification=channel_identification,
                message_identification=message_identification,
                request_body=EvaluateAuthorizationRulesRequestEntity(
                    EvaluateAuthorizationRules=EvaluateAuthorizationRulesEntity(
                        Account=AccountEntity(
                            AccountIdentification=AccountIdentificationEntity(
                                IdentifierValue=IdentifierValueEntity(
                                    Value=create_internal_transfers_request.CreateInternalTransfers.Payee.AccountDetails.AccountIdentification
                                )
                            )
                        )
                    )
                )
            )
        )
        
        if evaluate_rules_payer.statusCode != 200:
            Logger.error(f"savings-account-s/v1/authorization-rules/evaluate {evaluate_rules_payer.statusCode}")
            if evaluate_rules_payer.errors:
                return self.__easy_bian_response.easy_general_error_respond(CreateInternalTransfersResponseAdapter, evaluate_rules_payer.errors, evaluate_rules_payer.statusCode)
            return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))    
            
        if evaluate_rules_payee.statusCode != 200:
            Logger.error(f"savings-account-s/v1/authorization-rules/evaluate {evaluate_rules_payee.statusCode}")
            if evaluate_rules_payer.errors:
                return self.__easy_bian_response.easy_general_error_respond(CreateInternalTransfersResponseAdapter, evaluate_rules_payee.errors, evaluate_rules_payee.statusCode)
            return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098)) 
        
        if evaluate_rules_payer.data.get('CreateInternalTransfers', False) != True:
            Logger.error(f"Error {MessageException.getErrorByCode(6018, evaluate_rules_payer.data.get('ReasonCreateInternalTransfers', 'Unknown'))}")
            return self.__easy_bian_response.easy_error_respond("6018", MessageException.getErrorByCode(6018, evaluate_rules_payer.data.get('ReasonCreateInternalTransfers', 'Unknown')))
        
        if evaluate_rules_payee.data.get('ReceiveInternalTransfers', False) != True:
            Logger.error(f"Error {MessageException.getErrorByCode(6019, evaluate_rules_payer.data.get('ReasonReceiveInternalTransfers', 'Unknown'))}")
            return self.__easy_bian_response.easy_error_respond("6019", MessageException.getErrorByCode(6019, evaluate_rules_payer.data.get('ReasonReceiveInternalTransfers', 'Unknown')))
        
        operation = CreateProcedureInternalTransfersRequestEntity(
                CreateProcedureInternalTransfers=CreateProcedureInternalTransfersEntity(
                    PartyReference=PartyReferenceEntity(
                        Identification=create_internal_transfers_request.CreateInternalTransfers.PartyReference.Identification
                    ),
                    AccountHolders=[AccountHolderEntity(CustomerIdentificationNumber=holder.CustomerIdentificationNumber, SignatureRequiredIndicator=holder.SignatureRequiredIndicator, PayerIndicator=holder.PayerIndicator) for holder in create_internal_transfers_request.CreateInternalTransfers.AccountHolders],
                    FeesTransaction=[FeeTransactionEntity(FeeTypeIdentification=fee.FeeTypeIdentification, AppliedFeeAmount=fee.AppliedFeeAmount) for fee in create_internal_transfers_request.CreateInternalTransfers.FeesTransaction],
                    Payee=PayeeEntity(
                        AccountDetails=AccountDetailsEntity(
                            AccountIdentification=create_internal_transfers_request.CreateInternalTransfers.Payee.AccountDetails.AccountIdentification
                        ),
                        BankOperation=BankOperationEntity(
                            CustomerIndicator=create_internal_transfers_request.CreateInternalTransfers.Payee.BankOperation.CustomerIndicator
                        )
                    ),
                    Payer=PayerEntity(
                        AccountDetails=AccountDetailsEntity(
                            AccountIdentification=create_internal_transfers_request.CreateInternalTransfers.Payer.AccountDetails.AccountIdentification
                        ),
                        CurrencyDetails=CurrencyDetailsEntity(
                            CurrencyInternalIdentifier=create_internal_transfers_request.CreateInternalTransfers.Payer.CurrencyDetails.CurrencyInternalIdentifier
                        )
                    ),
                    Branch=BranchEntity(
                        BranchIdentification=create_internal_transfers_request.CreateInternalTransfers.Branch.BranchIdentification
                    ),
                    PaymentTransactionAmount=create_internal_transfers_request.CreateInternalTransfers.PaymentTransactionAmount,
                    PaymentTransactionPurposeIdentifier=create_internal_transfers_request.CreateInternalTransfers.PaymentTransactionPurposeIdentifier,
                    Transaction=TransactionEntity(
                        AdditionalInformation=create_internal_transfers_request.CreateInternalTransfers.Transaction.AdditionalInformation if create_internal_transfers_request.CreateInternalTransfers.Transaction != None else None    
                    )
                
                )
        )

        device = DeviceMapper.to_entity(create_internal_transfers_request.CreateInternalTransfers.Device)

        if channel_identification == "11":
            fraud_response = await self.__call_internal_transfers_risk_assesment.evaluate_risk(
                channel_identification=channel_identification,
                message_identification=message_identification,
                request_body= operation,
                device=device
            )

            # Evaluar respuesta de Ceptinel
            if fraud_response.statusCode == 200 and fraud_response.data:
                fraud_indicator = fraud_response.data.get('EvaluationTransactionResponse', {}).get('FraudIndicator', {})
                fraud_detected = fraud_indicator.get('FraudDetected', False)
                recommended_action = fraud_indicator.get('RecommendedAction', 'ALLOW')

                if fraud_detected or recommended_action == "BLOCK":
                    return self.__easy_bian_response.easy_error_respond("6020", MessageException.getErrorByCode(6020))

        create_transfers: BaseResponseEntity = await self.__call_payment_order_internal_transfers.create(
            channel_identification=channel_identification,
            message_identification=message_identification,
            request_body= operation
        )
        
        if create_transfers.statusCode != 200:
            Logger.error(f"payment-order-s/v1/procedure/internal-transfers/create {create_transfers.statusCode}")
            if create_transfers.errors:
                return self.__easy_bian_response.easy_general_error_respond(CreateInternalTransfersResponseAdapter, create_transfers.errors, create_transfers.statusCode)
            return self.__easy_bian_response.easy_error_respond("4098", MessageException.getErrorByCode(4098))  
        
        return self.__easy_bian_response.easy_success_respond(CreateInternalTransfersResponseAdapter,
            CreateInternalTransfersRes(
                AccountBalances=[AccountBalanceAdapter(BalanceType=balance.get('BalanceType'), BalanceAmount=balance.get('BalanceAmount')) for balance in create_transfers.data.get('AccountBalances', [])],
                MoneyTransferInstruction=MoneyTransferInstructionAdapter(
                    MoneyTransferInstructionKardexID=create_transfers.data.get('MoneyTransferInstruction', {}).get('MoneyTransferInstructionKardexID'),
                    MoneyTransferInstructionAmount=MoneyTransferInstructionAmountAdapter(
                        Value=create_transfers.data.get('MoneyTransferInstruction', {}).get('MoneyTransferInstructionAmount', {}).get('Value')
                    ),
                    Commission=CommissionAdapter(
                        Amount=CommissionAmountAdapter(
                            Value=create_transfers.data.get('MoneyTransferInstruction', {}).get('Commission', {}).get('Amount', {}).get('Value')
                        )
                    ),
                    TransactionTax=create_transfers.data.get('MoneyTransferInstruction', {}).get('TransactionTax')
                ),
                TransactionDateTime=create_transfers.data.get('TransactionDateTime'),
                MoneyTransferTransaction=MoneyTransferTransactionAdapter(
                    MoneyTransferTransactionKardexID=create_transfers.data.get('MoneyTransferTransaction', {}).get('MoneyTransferTransactionKardexID'),
                    MoneyTransferTransactionAmount=MoneyTransferTransactionAmountAdapter(
                        Value=create_transfers.data.get('MoneyTransferTransaction', {}).get('MoneyTransferTransaction', {}).get('Value')
                    )
                )
            )
        )