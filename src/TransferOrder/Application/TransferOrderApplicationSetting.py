from TransferOrder.Application.Interfaces.IPaymentOrderProcedureApplication import IPaymentOrderProcedureApplication
from TransferOrder.Application.Usecases.TransferOrderCase.PaymentOrderProcedureCase import PaymentOrderProcedureCase
from TransferOrder.Domain.Interfaces.IClaClientesQueryInfrastructure import IClaClientesQueryInfrastructure
from TransferOrder.Domain.Interfaces.IMailServiceInfrastructure import IMailServiceInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentExecutionServiceFeeQueryInfrasctucture import IPaymentExecutionServiceFeeQueryInfrasctucture
from TransferOrder.Domain.Interfaces.IPaymentInitiationSCommandInfrastructure import IPaymentInitiationSCommandInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureExternalTransfersRiskAssesment import IPaymentOrderProcedureExternalTransfersRiskAssesment
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInfrastructure import IPaymentOrderProcedureInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderCommandInfrastructure import IPaymentOrderCommandInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersRiskAssesment import IPaymentOrderProcedureInternalTransfersRiskAssesment
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Infrastructure.ClaClientesInfrastructure.Queries.ClaClientesQuery import ClaClientesQuery
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Commands.FraudExternalTransfersRiskAssesmentCommand import FraudExternalTransfersRiskAssesmentCommand
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Commands.FraudInternalTransfersRiskAssesmentCommand import FraudInternalTransfersRiskAssesmentCommand
from TransferOrder.Infrastructure.Mail.MailServiceCommand import MailServiceCommand
from TransferOrder.Infrastructure.PaymentExecutionServiceFeesInfrastructure.Queries.PaymentExecutionServiceFeeQuery import PaymentExecutionServiceFeeQuery
from TransferOrder.Infrastructure.PaymentInitiationS.Commands.PaymentInitiationSCommand import PaymentInitiationSCommand
from TransferOrder.Infrastructure.PaymentOrderS.Commands.PaymentOrderCommand import PaymentOrderCommand
from TransferOrder.Infrastructure.TransferOrderInfrastrucuture.Commands.PaymentOrderProcedureCommand import PaymentOrderProcedureCommand
from TransferOrder.Infrastructure.TransferOrderInfrastrucuture.Commands.TransferOrderCommand import TransferOrderCommand
from TransferOrder.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from TransferOrder.Infrastructure.TransferOrderInfrastrucuture.Commands.ContactSweepCommand import ContactSweepCommand
from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Application.Usecases.TransferOrderCase.TransferOrderCase import TransferOrderCase
from TransferOrder.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication
from TransferOrder.Application.Usecases.TransferOrderCase.ContactSweepCase import ContactSweepCase
from TransferOrder.Infrastructure.CoreDatabaseInfrastructure.Commands.LoggerEmitterCommand import LoggerEmitterCommand
from TransferOrder.Application.Usecases.TransferOrderCase.LoggerEmitterCase import LoggerEmitterCase
from TransferOrder.Application.Interfaces.ILoggerApplication import ILoggerApplication
from TransferOrder.Domain.Interfaces.ILoggerEmitterInfrastructure import ILoggerEmitterInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedurePaymentsInfrastructure import IPaymentOrderProcedurePaymentsInfrastructure
from TransferOrder.Infrastructure.ProcedureInfrastructure.Commands.PaymentOrderProcedurePaymentsCommand import PaymentOrderProcedurePaymentsCommand
from TransferOrder.Domain.Interfaces.IClaPagosInfrastructure import IClaPagosInfrastructure
from TransferOrder.Infrastructure.ClaPagosInfrastructure.Commands.ClaPagosCommand import ClaPagosCommand
from TransferOrder.Domain.Interfaces.ISavingAccountInfrastructure import ISavingAccountInfrastructure
from TransferOrder.Infrastructure.SavingAccountInfrastructure.Queries.SavingAccoutQuery import SavingAccountQuery
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersInfrastructure import IPaymentOrderProcedureInternalTransfersInfrastructure
from TransferOrder.Infrastructure.ProcedureInfrastructure.Commands.PaymentOrderProcedureInternalTransfersCommand import PaymentOrderProcedureInternalTransfersCommand
from TransferOrder.Application.Interfaces.IInternalTransfersCaseApplication import IInternalTransfersCaseApplication
from TransferOrder.Application.Usecases.TransferOrderCase.InternalTransfersCase import InternalTransfersCase

from Core.Domain.Commons.DependencyContainer import register_dependency
# ********************************************************************************************************          
# * Copyright © 2024 Caja Los Andes - All rights reserved.   
# * 
# * Info                  : Dependency injection Handler.
# *
# * By                    : Victor Jhampier Caxi Maquera
# * Email/Mobile/Phone    : vcaxi@cajalosandes.pe/victorjhampier@gmail.com | 968991*14
# *
# * Creation date         : 07/04/2024
# * 
# **********************************************************************************************************

class TransferOrderApplicationSetting:
    def __init__(self) -> None:
        # Infrastructure
        register_dependency(ITransferOrderInfrastructure, TransferOrderCommand)
        register_dependency(IContactSweepInfrastructure, ContactSweepCommand)
        register_dependency(IPaymentOrderProcedureInfrastructure, PaymentOrderProcedureCommand)
        register_dependency(IMailServiceInfrastructure, MailServiceCommand)
        register_dependency(IClaClientesQueryInfrastructure, ClaClientesQuery)
        register_dependency(IPaymentInitiationSCommandInfrastructure, PaymentInitiationSCommand)
        register_dependency(IPaymentExecutionServiceFeeQueryInfrasctucture, PaymentExecutionServiceFeeQuery)
        register_dependency(IPaymentOrderCommandInfrastructure, PaymentOrderCommand)
        register_dependency(IPaymentOrderProcedurePaymentsInfrastructure, PaymentOrderProcedurePaymentsCommand)
        register_dependency(IClaPagosInfrastructure, ClaPagosCommand)
        register_dependency(ISavingAccountInfrastructure, SavingAccountQuery)
        register_dependency(IPaymentOrderProcedureInternalTransfersInfrastructure, PaymentOrderProcedureInternalTransfersCommand)
        register_dependency(IPaymentOrderProcedureInternalTransfersRiskAssesment, FraudInternalTransfersRiskAssesmentCommand)
        register_dependency(IPaymentOrderProcedureExternalTransfersRiskAssesment, FraudExternalTransfersRiskAssesmentCommand)
        
        # Application
        register_dependency(ITransferOrderCaseApplication, TransferOrderCase)
        register_dependency(IContactSweepCaseApplication, ContactSweepCase)
        register_dependency(IPaymentOrderProcedureApplication, PaymentOrderProcedureCase)
        register_dependency(IInternalTransfersCaseApplication, InternalTransfersCase)
        
        # Logger
        register_dependency(ILoggerEmitterInfrastructure, LoggerEmitterCommand)
        register_dependency(ILoggerApplication, LoggerEmitterCase)