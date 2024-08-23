from Commission.Application.Interfaces.ICommissionCaseApplication import ICommissionCaseApplication
from Commission.Domain.Interfaces.ICommissionInfrastructure import ICommissionInfrastructure
from Commission.Application.Usecases.CommissionCase.CommissionCase import CommissionCase
from Commission.Infrastructure.CommissionInfrastrucuture.Commands.CommissionCommand import CommissionCommand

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

class CommissionApplicationSetting:
    def __init__(self) -> None:
        # Infrastructure
        register_dependency(ICommissionInfrastructure, CommissionCommand)

        # Application
        register_dependency(ICommissionCaseApplication, CommissionCase)