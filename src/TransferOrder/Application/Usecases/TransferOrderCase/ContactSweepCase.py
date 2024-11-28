from Core.Domain.Commons.DependencyContainer import get_dependency
from typing import Optional

from TransferOrder.Application.Interfaces.IContactSweepCaseApplication import IContactSweepCaseApplication
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterRequestEntity import ContactSweepRegisterRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateRequestEntity import ContactSweepUpdateRequestEntity
from TransferOrder.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterResponseEntity import ContactSweepRegisterResponseEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateResponseEntity import ContactSweepUpdateResponseEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepControlResponseEntity import ContactSweepControlResponseEntity

from TransferOrder.Application.Adapters.ResponseAdapter import ResponseAdapter
from TransferOrder.Application.Adapters.GlobalErrorAdapter import GlobalErrorAdapter
from TransferOrder.Application.Helpers.EasyResponseHelper import EasyResponseHelper

class ContactSweepCase(IContactSweepCaseApplication):
    def __init__(self) -> None:
        self.__contact_sweep:IContactSweepInfrastructure = get_dependency(IContactSweepInfrastructure)
        self.__easy_response= EasyResponseHelper()
    
    async def contact_sweep_phone_register(self, channelIdentification:Optional[str], messageIdentification:Optional[str], identificationForAccount:Optional[str], request: Optional[ContactSweepRegisterRequestEntity])->ResponseAdapter:
        try:
            result: ContactSweepRegisterResponseEntity = await self.__contact_sweep.contact_sweep_phone_register(channelIdentification, messageIdentification, identificationForAccount, request)
        except Exception as ex:
            raise Exception(f"Error al consultar el barrido :: {repr(ex)}")
        if result.RegisterContactSweepPhoneResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        
        return self.__easy_response.EasyEmptyRespond()
    
    async def contact_sweep_account_update(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str], request: Optional[ContactSweepUpdateRequestEntity])->ResponseAdapter:
        try:
            result: ContactSweepUpdateResponseEntity = await self.__contact_sweep.contact_sweep_account_update(channelIdentification, messageIdentification, customerIdentificationNumber, request)
        except Exception as ex:
            raise Exception(f"Error al consultar el barrido :: {repr(ex)}")
        if result.UpdateContactSweepAccountResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        return self.__easy_response.EasyEmptyRespond()
        
    async def contact_sweep_phone_control(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str]) -> ResponseAdapter:
        try:
            result: ContactSweepControlResponseEntity = await self.__contact_sweep.contact_sweep_phone_control(channelIdentification, messageIdentification, customerIdentificationNumber)
        except Exception as ex:
            raise Exception(f"Error al consultar el barrido :: {repr(ex)}")
        if result.ControlContactSweepPhoneResponse is not None:
            return self.__easy_response.EasySuccessRespond(result.dict())
        if result.errors is not None:
            errors = [GlobalErrorAdapter(status_code=error.status_code, message=error.message) for error in result.errors]
            return self.__easy_response.EasyListErrorRespond(errors)
        return self.__easy_response.EasyEmptyRespond()