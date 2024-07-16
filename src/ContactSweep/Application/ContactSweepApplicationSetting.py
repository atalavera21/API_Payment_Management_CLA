from ContactSweep.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication
from ContactSweep.Application.Usecases.ContactSweep.ContactSweepCase import ContactSweepCase
from ContactSweep.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from ContactSweep.Infrastructure.ContactSweepInfrastructure.Commands.ContactSweepCommand import ContactSweepCommand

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

class ContactSweepApplicationSetting:
    def __init__(self) -> None:
        # Infrastructure
        register_dependency(IContactSweepInfrastructure, ContactSweepCommand)

        # Application
        register_dependency(IContactSweepCaseApplication, ContactSweepCase)