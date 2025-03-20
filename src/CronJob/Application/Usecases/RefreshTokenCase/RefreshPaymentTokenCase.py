from Core.Domain.Commons.DependencyContainer import get_dependency
from CronJob.Application.Interfaces import IRefreshPaymentTokenApplication
from CronJob.Domain.Interfaces import ITokenAuthInfraestructure
from Core.Infrastructure.GlobalState.GlobalState import GlobalStates
import asyncio

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

class RefreshPaymentTokenCase(IRefreshPaymentTokenApplication):
    def __init__(self) -> None:                    
        self.__Token: ITokenAuthInfraestructure = get_dependency(ITokenAuthInfraestructure)

    async def get_token_client(self) -> str:
        return await self.__Token.auth_payment_credentials()

    def start_get_token(self, loop):
        asyncio.run_coroutine_threadsafe(self.__Token.auth_payment_credentials(), loop)
    
    def start_token_job(self, loop):
        scheduler = BackgroundScheduler()
        scheduler.add_job(lambda: self.start_get_token(loop), IntervalTrigger(seconds=GlobalStates.get_value("tknPaymentExp") or 180))
        scheduler.start()