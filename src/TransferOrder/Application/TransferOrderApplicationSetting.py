from TransferOrder.Domain.Interfaces.ITransferOrderInfrastructure import ITransferOrderInfrastructure
from TransferOrder.Infrastructure.TransferOrderInfrastrucuture.Commands.TransferOrderCommand import TransferOrderCommand
from TransferOrder.Application.Interfaces.ITransferOrderCaseApplication import ITransferOrderCaseApplication
from TransferOrder.Application.Usecases.PaymentToInformationAssociationCase.TransferOrderCase import TransferOrderCase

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

        # Application
        register_dependency(ITransferOrderCaseApplication, TransferOrderCase)