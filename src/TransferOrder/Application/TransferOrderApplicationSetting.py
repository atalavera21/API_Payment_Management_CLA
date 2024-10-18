from TransferOrder.Application.Interfaces.IPaymentOrderProcedureApplication import IPaymentOrderProcedureApplication
from TransferOrder.Application.Usecases.TransferOrderCase.PaymentOrderProcedureCase import PaymentOrderProcedureCase
from TransferOrder.Domain.Interfaces.IMailServiceInfrastructure import IMailServiceInfrastructure
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInfrastructure import IPaymentOrderProcedureInfrastructure
from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Infrastructure.Mail.MailServiceCommand import MailServiceCommand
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

        # Application
        register_dependency(ITransferOrderCaseApplication, TransferOrderCase)
        register_dependency(IContactSweepCaseApplication, ContactSweepCase)
        register_dependency(IPaymentOrderProcedureApplication, PaymentOrderProcedureCase)
        
        # Logger
        register_dependency(ILoggerEmitterInfrastructure, LoggerEmitterCommand)
        register_dependency(ILoggerApplication, LoggerEmitterCase)