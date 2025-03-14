from Core.Domain.Commons.DependencyContainer import register_dependency
from CronJob.Application.Usecases.RefreshTokenCase.RefreshPaymentTokenCase import RefreshPaymentTokenCase
from CronJob.Application.Usecases.CronJobCase.CronJobCase import CronJobCase
from CronJob.Domain.Interfaces import ITokenAuthInfraestructure
from CronJob.Application.Interfaces import IRefreshInternalTokenApplication, IRefreshOnpremiseTokenApplication, ICronJobApplication, IRefreshPaymentTokenApplication
from CronJob.Infrastructure.TokenInfrastructure.Queries.TokenAuthQuery import TokenAuthQuery

# ********************************************************************************************************          
# * Copyright © 2024 Victor Jhampier Caxi - All rights reserved.   
# * 
# * Info                  : Dependency injection Handler.
# *
# * By                    : Victor Jhampier Caxi Maquera
# * Email/Mobile/Phone    : victorjhampier@gmail.com | 968991*14
# *
# * Creation date         : 07/04/2024
# * 
# **********************************************************************************************************

class CronJobApplicationSetting:
    def __init__(self) -> None:

        #APLICATION
        register_dependency(ICronJobApplication, CronJobCase)
        register_dependency(IRefreshPaymentTokenApplication, RefreshPaymentTokenCase)
        
        #INFRASTRUCTURE
        register_dependency(ITokenAuthInfraestructure, TokenAuthQuery)