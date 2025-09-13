from abc import ABC, abstractmethod
from Comisiones.Domain.Entity.Calcular.ExecuteInternalTransfersResponse import CommissionCalculateAdapter 
from Comisiones.Domain.Entity.Registrar.RegExecuteInternalTransfersResponse import RegExecuteInternalTransfersResponse
from Comisiones.Domain.Entity.Actualizar.ActExecuteInternalTransfersResponse import ActExecuteInternalTransfersResponse
from Comisiones.Domain.Entity.Listar.ListExecuteInternalTransfersResponse import ListExecuteInternalTransfersResponse 
from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import  CommisionIdentifierAdapter
from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter  
from Comisiones.Domain.Entity.Actualizar.ActualizarQueryDataEntity import *
from typing import Optional


class IComisionesQueryCaseApplication(ABC):
##############################################################################################################################
    #BIANAPI 4 Calcular
 ##########################################################
    @abstractmethod
    async def post_comision_calcular(self, channelIdentification: str, messageIdentification: str, customerIndicator: Optional[bool], customerIdentificationNumber: Optional[int], body: CalculateCommissionIndentifierAdapter) -> CommissionCalculateAdapter:
        pass
##########################################################

  #BIANAPI 5 REGISTRAR
 ########################################################## 
    @abstractmethod
    async def post_comision_registar(self, channelIdentification: str, messageIdentification: str, body)->RegExecuteInternalTransfersResponse:
        pass   
##########################################################

     #BIANAPI 5 ACTUALIZAR
##########################################################
    @abstractmethod
    async def patch_comision_actualizar(self, channelIdentification: str, messageIdentification: str, commission_cod: int, body:REQUEST_UpdateServiceFeesInternalTransfers)->ActExecuteInternalTransfersResponse:
        pass   

##########################################################

  #BIANAPI 6 LISTAR
##########################################################
    @abstractmethod
    async def get_comision_listar(self, channelIdentification: str, messageIdentification: str,input: CommisionIdentifierAdapter)->ListExecuteInternalTransfersResponse:
        pass 
