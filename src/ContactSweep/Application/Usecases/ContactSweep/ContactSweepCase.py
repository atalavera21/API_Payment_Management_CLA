from Core.Application.Adpaters.ExternalExecute.ExternalResponseAdapter import ExternalResponseAdapter

from ContactSweep.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication
from ContactSweep.Domain.Entity.RetrieveContactSweepResponse import RetrieveContactSweepResponse
from ContactSweep.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from ContactSweep.Domain.Entity.ContactSweepRequest import ContactSweepRequest
from ContactSweep.Domain.Entity.RetrieveContactSweepResponse import RetrieveContactSweepResponse

from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.Adpaters.GlobalErrorAdapter import GlobalErrorAdapter
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency

class ContactSweepCase(IContactSweepCaseApplication):
    def __init__(self):
        self.__repo:ITransferOrderInfrastructure = get_dependency(IContactSweepInfrastructure)
        self.__easy_response= EasyResponseHelper()
    
    async def get_transfer_order_data(self, channelIdentification:str, messageIdentification:str, request:ContactSweepRequest) -> ResponseAdapter:
        
        try:
            result:RetrieveContactSweepResponse = await self.__repo.get_contactsweep_data(channelIdentification,messageIdentification,request)
        except ConnectionError as ce:
            raise Exception(f"Error de conexión a la BD {ce}")
        except Exception as ex:
            raise Exception(f"Error general interno {ex}")

        if result.RetrieveContactSweepResponse is not None:
            return self.__easy_response.EasySuccessExternalRespond(result.RegisterExternalTransfersResponse, "register")

        if result.error is not None:
            
            errors = [
                GlobalErrorAdapter(
                    status_code=error.status_code,
                    message=error.message
                ) for error in result.error
            ]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()