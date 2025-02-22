from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter
from Comisiones.Domain.Entity.Calcular.ExecuteInternalTransfersResponse import CommissionCalculateAdapter

from Comisiones.Domain.Entity.Registrar.RegistrarQueryDataEntity import RegisterServiceFeesInternalTransfers
from Comisiones.Domain.Entity.Registrar.RegExecuteInternalTransfersResponse import RegExecuteInternalTransfersResponse  

from Comisiones.Domain.Entity.Actualizar.ActualizarQueryDataEntity import REQUEST_UpdateServiceFeesInternalTransfers
from Comisiones.Domain.Entity.Actualizar.ActExecuteInternalTransfersResponse import ActExecuteInternalTransfersResponse  

from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import lisServiceFeesInternalTransfers 
from Comisiones.Domain.Entity.Listar.ListExecuteInternalTransfersResponse import ListExecuteInternalTransfersResponse 

from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import  CommisionIdentifierAdapter
from Comisiones.Domain.Interfaces.IComisionesQueryInfrastructure import IComisionesQueryInfrastructure

from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Comisiones.Infrastructure.External.ComisionesSetting import ComisionesSetting
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from dotenv import dotenv_values
import os 
import json

class ComisionesQueryCommand (IComisionesQueryInfrastructure):
    def __init__(self) -> None:
        self.__builder_api_client:IHttpClientApplication = get_dependency(IHttpClientApplication) 
    def filter_none_params(self, params: dict) -> dict:
        return {k: v for k, v in params.items() if v is not None}
 #BIANAPI 4 Calcular conexion
 ##########################################################

    async def post_comision_calcular(self, channelIdentification: str, messageIdentification: str, body) -> CommissionCalculateAdapter:
        urlBase = os.environ.get("URI_BASE")
        urlCommission = os.environ.get("URI_COMMISSION")
        endPoint = os.environ.get("URI_COMISIONES_CALCULAR")
        
        if not urlBase.endswith('/'):
            urlBase += '/'
        if not urlCommission.endswith('/'):
            urlCommission += '/'

        # Construye la URL completa
        fullUrl = urlBase + urlCommission + endPoint
       
        self.__builder_api_client.http(fullUrl)
        internal_transfers_dict = {
            "ExecuteInternalTransfers": {
                "Account": {
                    "AccountIdentification": {
                        "IdentifierValue":{
                            "Value": body.ExecuteInternalTransfers.Account.AccountIdentification.IdentifierValue.Value
                        }
                    },
                    "AccountType": {
                        "AccountTypeValue": body.ExecuteInternalTransfers.Account.AccountType.AccountTypeValue,
                        "AccountTypeIdentifier": body.ExecuteInternalTransfers.Account.AccountType.AccountTypeIdentifier
                    }
                },
                 "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeValue": body.ExecuteInternalTransfers.PersonIdentification.PersonType.PersonTypeValue,
                        "PersonTypeIdentifier": body.ExecuteInternalTransfers.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Product": {
                    "ProductIdentification": {
                        "Identifier": body.ExecuteInternalTransfers.Product.ProductIdentification.Identifier
                    }
                },
                "Transaction": {
                    "TransactionTypeIdentifier": body.ExecuteInternalTransfers.Transaction.TransactionTypeIdentifier,
                    "Amount": {
                        "Value": body.ExecuteInternalTransfers.Transaction.Amount.Value
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": body.ExecuteInternalTransfers.Transaction.CurrencyDetails.CurrencyInternalIdentifier,
                        "CurrencyCodeIdentifier": body.ExecuteInternalTransfers.Transaction.CurrencyDetails.CurrencyCodeIdentifier,
                        "CurrencyCode": body.ExecuteInternalTransfers.Transaction.CurrencyDetails.CurrencyCode,
                        "CurrencyName": body.ExecuteInternalTransfers.Transaction.CurrencyDetails.CurrencyName
                    }
                },
                "Location": {
                    "LocationCode": body.ExecuteInternalTransfers.Location.LocationCode
                },
                "Channel": {
                    "ChannelReference": body.ExecuteInternalTransfers.Channel.ChannelReference
                }
            }
        }
        self.__builder_api_client.header("channelIdentification", str(channelIdentification))
        self.__builder_api_client.header("messageIdentification", str(messageIdentification))
        response:HttpResponseEntity = await self.__builder_api_client.post(internal_transfers_dict)
        
        return response
       
        
    
    #BIANAPI 5 Registro 
    ########################################################## 

    async def post_comision_registar(self, channelIdentification: str, messageIdentification: str, body) -> RegExecuteInternalTransfersResponse:
        urlBase = os.environ.get("URI_BASE")
        urlCommission = os.environ.get("URI_COMMISSION")
        endPoint = os.environ.get("URI_COMISIONES_REGISTRO")
        
        if not urlBase.endswith('/'):
            urlBase += '/'
        if not urlCommission.endswith('/'):
            urlCommission += '/'

        # Construye la URL completa
        fullUrl = urlBase + urlCommission + endPoint
        self.__builder_api_client.http(fullUrl)
        reg = body.RegisterInternalTransfers.Commissions
        det = body.RegisterInternalTransfers
        data_dict = {
            "RegisterInternalTransfers": {
                "Account": {
                    "AccountType": {
                        "AccountTypeIdentifier": det.Account.AccountType.AccountTypeIdentifier
                    }
                },
                    "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeIdentifier": det.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Commissions": {
                    "Code": reg.Code,
                    "Type": reg.Type,
                    "InterplazaTransactionIndicator": reg.InterplazaTransactionIndicator if reg.InterplazaTransactionIndicator is not None else None,
                    "VariableRateIndicator": reg.VariableRateIndicator if reg.VariableRateIndicator is not None else None,
                    "DailyFreeOperationCount": reg.DailyFreeOperationCount if reg.DailyFreeOperationCount is not None else None,
                    "ActiveCommissionIndicator": reg.ActiveCommissionIndicator if reg.ActiveCommissionIndicator is not None else None,
                    "Amount": {
                        "Value": reg.Amount.Value,
                        "MaximumValue": reg.Amount.MaximumValue,
                        "MinimumValue": reg.Amount.MinimumValue
                    },
                    "VariableAmount":  {
                        "MinimumValue": reg.VariableAmount.MinimumValue,
                        "MaximumValue": reg.VariableAmount.MaximumValue
                    } if reg.VariableAmount else None,
                    "Transaction": {
                        "TransactionReasons": [int(reason) for reason in reg.Transaction.TransactionReasons],
                        "Channel": {
                            "ChannelReference": reg.Transaction.Channel.ChannelReference,
                            "ChannelDescription": reg.Transaction.Channel.ChannelDescription
                        }
                    },
                    "Product": {
                        "AdditionalProductCode": reg.Product.AdditionalProductCode,
                        "Module": {
                            "ModuleReference": reg.Product.Module.ModuleReference
                        },
                        "Channel": {
                            "ChannelReference": reg.Product.Channel.ChannelReference,
                            "ChannelDescription": reg.Product.Channel.ChannelDescription
                        } if reg.Product.Channel else None
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": reg.CurrencyDetails.CurrencyInternalIdentifier
                    }
                }
            }
        }
        self.__builder_api_client.header("channelIdentification", str(channelIdentification))
        self.__builder_api_client.header("messageIdentification", str(messageIdentification))
        response:HttpResponseEntity = await self.__builder_api_client.post(data_dict)
       
        return response 
    
     #BIANAPI 5 Actualizar
   ##########################################################  

    async def patch_comision_actualizar(self, channelIdentification: str, messageIdentification: str, commission_cod: int, body)->ActExecuteInternalTransfersResponse:
        urlBase = os.environ.get("URI_BASE")
        urlCommission = os.environ.get("URI_COMMISSION")
        endPoint = os.environ.get("URL_COMISIONES_ACTUALIZAR")
        
        if not urlBase.endswith('/'):
            urlBase += '/'
        if not urlCommission.endswith('/'):
            urlCommission += '/'

        # Construye la URL completa
        fullUrl = urlBase + urlCommission + endPoint
       
        self.__builder_api_client.http(fullUrl)
        reg = body.UpdateInternalTransfers.Commissions
        det = body.UpdateInternalTransfers
        data_dict = {
            "UpdateInternalTransfers": {
                "Account": {
                    "AccountType": {
                        "AccountTypeIdentifier": det.Account.AccountType.AccountTypeIdentifier
                    }
                },
                    "PersonIdentification": {
                    "PersonType": {
                        "PersonTypeIdentifier": det.PersonIdentification.PersonType.PersonTypeIdentifier
                    }
                },
                "Commissions": {
                    "Code": reg.Code,
                    "Type": reg.Type,
                    "InterplazaTransactionIndicator": reg.InterplazaTransactionIndicator if reg.InterplazaTransactionIndicator is not None else None,
                    "VariableRateIndicator": reg.VariableRateIndicator if reg.VariableRateIndicator is not None else None,
                    "DailyFreeOperationCount": reg.DailyFreeOperationCount if reg.DailyFreeOperationCount is not None else None,
                    "ActiveCommissionIndicator": reg.ActiveCommissionIndicator if reg.ActiveCommissionIndicator is not None else None,
                    "Amount": {
                        "Value": reg.Amount.Value,
                        "MaximumValue": reg.Amount.MaximumValue,
                        "MinimumValue": reg.Amount.MinimumValue
                    },
                    "VariableAmount":  {
                        "MinimumValue": reg.VariableAmount.MinimumValue,
                        "MaximumValue": reg.VariableAmount.MaximumValue
                    } if reg.VariableAmount else None,
                    "Transaction": {
                        "TransactionReasons": [int(reason) for reason in reg.Transaction.TransactionReasons],
                        "Channel": {
                            "ChannelReference": reg.Transaction.Channel.ChannelReference,
                            "ChannelDescription": reg.Transaction.Channel.ChannelDescription
                        }
                    },
                    "Product": {
                        "AdditionalProductCode": reg.Product.AdditionalProductCode,
                        "Module": {
                            "ModuleReference": reg.Product.Module.ModuleReference
                        },
                        "Channel": {
                            "ChannelReference": reg.Product.Channel.ChannelReference,
                            "ChannelDescription": reg.Product.Channel.ChannelDescription
                        } if reg.Product.Channel else None
                    },
                    "CurrencyDetails": {
                        "CurrencyInternalIdentifier": reg.CurrencyDetails.CurrencyInternalIdentifier
                    }
                }
            }
        }
        self.__builder_api_client.header("channelIdentification", str(channelIdentification))
        self.__builder_api_client.header("messageIdentification", str(messageIdentification))
        self.__builder_api_client.header("CommissionCode", str(commission_cod)) 
        response:HttpResponseEntity = await self.__builder_api_client.patch(data_dict)
       
        return response 
    
##########################################################


  #BIANAPI 6 LISTAR
##########################################################
    async def get_comision_listar(self, channelIdentification: str, messageIdentification: str, input: CommisionIdentifierAdapter) -> ListExecuteInternalTransfersResponse:
        urlBase = os.environ.get("URI_BASE")
        urlCommission = os.environ.get("URI_COMMISSION")
        endPoint = os.environ.get("URI_COMISIONES_LISTAR")
        
        if not urlBase.endswith('/'):
            urlBase += '/'
        if not urlCommission.endswith('/'):
            urlCommission += '/'

        # Construye la URL completa
        fullUrl = urlBase + urlCommission + endPoint
        
        self.__builder_api_client.http(fullUrl)
        self.__builder_api_client.header("channelIdentification", str(channelIdentification))
        self.__builder_api_client.header("messageIdentification", str(messageIdentification))
        get_params = self.filter_none_params({
            'AdditionalProductCode': input.AdditionalProductCode,
            'ProductChannelReference': input.ProductChannelReference,
            'TransactionChannelReference': input.TransactionChannelReference,
            'AccountTypeIdentifier': input.AccountTypeIdentifier,
            'PersonTypeIdentifier': input.PersonTypeIdentifier,
            'CurrencyInternalIdentifier': input.CurrencyInternalIdentifier,
            'ComissionType': input.ComissionType,
            'InterplazaIndicator': input.InterplazaIndicator
        })
        self.__builder_api_client.params(get_params)
        response:HttpResponseEntity = await self.__builder_api_client.get()

        return response

########################################################## 
 