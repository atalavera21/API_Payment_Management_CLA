from Comisiones.Application.Interfaces.IComisionQueryCaseApplication import IComisionesQueryCaseApplication
from Comisiones.Domain.Interfaces.IInternalTransfersInfrastructure import IInternalTransfersInfrastructure
from Comisiones.Infrastructure.External.Commands.InternalTransfersQuery import InternalTransfersQuery
from Comisiones.Application.Usecases.ComisionesQueryCase import ComisionesQueryCase
from Comisiones.Domain.Interfaces.IComisionesQueryInfrastructure import IComisionesQueryInfrastructure

from Comisiones.Infrastructure.External.Commands.ComisionesQueryCommand import ComisionesQueryCommand
from Core.Domain.Commons.DependencyContainer import register_dependency

class ComisionesApplicationSetting:
    def __init__(self) -> None:
        # Infrastructure
        register_dependency(IComisionesQueryInfrastructure, ComisionesQueryCommand)
        register_dependency(IInternalTransfersInfrastructure, InternalTransfersQuery)
        # Application
        register_dependency(IComisionesQueryCaseApplication, ComisionesQueryCase)
