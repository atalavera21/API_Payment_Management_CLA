from Core.Domain.Commons.DependencyContainer import get_dependency
from CronJob.Application.Interfaces import IRefreshInternalTokenApplication, IRefreshOnpremiseTokenApplication, ICronJobApplication, IRefreshPaymentTokenApplication
import asyncio

class CronJobCase(ICronJobApplication):
    def __init__(self):                    
        self.token_payment: IRefreshPaymentTokenApplication = get_dependency(IRefreshPaymentTokenApplication)
        
    async def add_loop_jobs(self):
        #Token Interno AppClientes
        
        #Token OnPremise
        await self.token_payment.get_token_client()
        loop = asyncio.get_event_loop()
        self.token_payment.start_token_job(loop)
        
