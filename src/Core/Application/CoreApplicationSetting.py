from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication
from Core.Application.Usecases.HttpCase.HttpClientUsecase import HttpClientUsecase
from Core.Application.Usecases.LoggerCase.LogUsecase import LogUsecase
from Core.Domain.Commons.DependencyContainer import register_dependency
from Core.Domain.Interfaces.IHttpClientInfrastructure import IHttpClientInfrastructure
from Core.Domain.Interfaces.ILoggerInfraestructure import ILoggerInfraestructure
from Core.Infrastructure.CoreDatabaseInfrastructure.Commands.LoggerCommand import LoggerCommand
from Core.Infrastructure.HttpClientInfrastrucuture.HttpClientContext import HttpClientContext

class CoreApplicationSetting:
    def __init__(self) -> None:
        register_dependency(ILoggerInfraestructure, LoggerCommand)
        register_dependency(ILoggerApplication, LogUsecase)
        register_dependency(IHttpClientInfrastructure, HttpClientContext)
        register_dependency(IHttpClientApplication, HttpClientUsecase)