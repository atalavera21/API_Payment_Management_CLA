from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from Core.Application.Interfaces.ILoggerApplication import ILoggerApplication as IMainLoggerApplication

from TransferOrder.Domain.Interfaces.IContactSweepInfrastructure import IContactSweepInfrastructure
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterRequestEntity import ContactSweepRegisterRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateRequestEntity import ContactSweepUpdateRequestEntity
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepRegisterResponseEntity import ContactSweepRegisterResponseEntity, RegisterContactSweepPhoneResponse
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepUpdateResponseEntity import ContactSweepUpdateResponseEntity, UpdateContactSweepAccountResponse
from TransferOrder.Domain.Entity.ContactSweep.ContactSweepControlResponseEntity import ContactSweepControlResponseEntity, ControlContactSweepPhoneResponse
from TransferOrder.Domain.Entity.FieldErrorEntity import FieldErrorEntity

from datetime import datetime
from typing import Optional

import json
import os
import logging

class ContactSweepCommand(IContactSweepInfrastructure):
    def __init__(self)->None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication)
        self.__base_uri_transf = os.environ.get("URI_BASE_TRANSF", "").rstrip('/')
    
    async def contact_sweep_phone_register(self, channelIdentification:Optional[str], messageIdentification:Optional[str], identificationForAccount:Optional[str], request: ContactSweepRegisterRequestEntity)->ContactSweepRegisterResponseEntity:
        consulta_base_uri = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')
        consulta_register_uri = os.environ.get("URI_CONTACT_SWEEP_REGISTER", "").strip('/')
        full_uri = f"{self.__base_uri_transf}/{consulta_base_uri}/{consulta_register_uri}"
        
        request_json = request.dict()
        
        self.__builder_api_client.http(full_uri)
        
        self.__builder_api_client.headers({
            "channelIdentification": channelIdentification,
            "messageIdentification": messageIdentification,
            "identificationForAccount" : identificationForAccount
        })
        
        try:
            result: HttpResponseEntity = await self.__builder_api_client.post(request_json)
        except Exception as ex:
            raise Exception(f"Error al consultar servidor :: {str(ex)}")
        
        if "errors" in result.Content:
            error_list = result.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]
            return ContactSweepRegisterResponseEntity(RegisterContactSweepPhoneResponse=None, errors=field_error_entities)
        
        data = result.Content["RegisterContactSweepPhoneResponse"]
        
        data_response = RegisterContactSweepPhoneResponse(
            RecordIdentification=data["RecordIdentification"],
            RecordStatus=data["RecordStatus"]
        )
        
        return ContactSweepRegisterResponseEntity(
            RegisterContactSweepPhoneResponse = data_response,
            errors=None
        )
    
    async def contact_sweep_account_update(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str], request: ContactSweepUpdateRequestEntity)->ContactSweepUpdateResponseEntity:
        consulta_base_uri = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')
        consulta_update_uri = os.environ.get("URI_CONTACT_SWEEP_UPDATE", "").strip('/')
        full_uri = f"{self.__base_uri_transf}/{consulta_base_uri}/{consulta_update_uri}"
        
        request_json = request.dict()
        
        self.__builder_api_client.http(full_uri)
        
        self.__builder_api_client.headers({
            "channelIdentification": channelIdentification,
            "messageIdentification": messageIdentification,
            "customerIdentificationNumber": customerIdentificationNumber
        })
        
        try:
            result: HttpResponseEntity = await self.__builder_api_client.patch(request_json)
        except Exception as ex:
            raise Exception(f"Error al consultar servidor :: {str(ex)}")
        
        if "errors" in result.Content:
            error_list = result.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]
            return ContactSweepUpdateResponseEntity(UpdateContactSweepAccountResponse=None, errors=field_error_entities)
        
        data = result.Content["UpdateContactSweepAccountResponse"]
        data_response = UpdateContactSweepAccountResponse(
            RecordIdentification=data["RecordIdentification"],
            RecordStatus=data["RecordStatus"]
        )
        return ContactSweepUpdateResponseEntity(
            UpdateContactSweepAccountResponse=data_response,
            errors=None
        )
    
    async def contact_sweep_phone_control(self, channelIdentification:Optional[str], messageIdentification:Optional[str], customerIdentificationNumber: Optional[str]) -> ContactSweepControlResponseEntity:
        consulta_base_uri = os.environ.get("URI_TRANSF_CONSULTA", "").strip('/')
        consulta_control_uri = os.environ.get("URI_CONTACT_SWEEP_CONTROL", "").strip('/')
        full_uri = f"{self.__base_uri_transf}/{consulta_base_uri}/{consulta_control_uri}"
        
        self.__builder_api_client.http(full_uri)
        
        self.__builder_api_client.headers({
            "channelIdentification": channelIdentification,
            "messageIdentification": messageIdentification,
            "customerIdentificationNumber": customerIdentificationNumber
        })
        
        try:
            result: HttpResponseEntity = await self.__builder_api_client.patch()
        except Exception as ex:
            raise Exception(f"Error al consultar servidor :: {str(ex)}")
        
        if "errors" in result.Content:
            error_list = result.Content["errors"]
            field_error_entities = [FieldErrorEntity(**error) for error in error_list]
            return ContactSweepControlResponseEntity(ControlContactSweepPhoneResponse=None, errors=field_error_entities)
        
        data = result.Content["ControlContactSweepPhoneResponse"]
        data_response = ControlContactSweepPhoneResponse(
            RecordIdentification=data["RecordIdentification"],
            RecordStatus=data["RecordStatus"]
        )
        return ContactSweepControlResponseEntity(
            ControlContactSweepPhoneResponse=data_response,
            errors=None
        )
        
        