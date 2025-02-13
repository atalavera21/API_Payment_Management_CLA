from enum import Enum
import os

 #BIANAPI 4 Calcular conexion
 ##########################################################
class ComisionesSetting(str, Enum):
    URL_COMISIONES_CALCULAR:str = "http://localhost:5234/payment-execution-s/v1.0/service-fees/internal-transfers/execute" 
    
    
 #BIANAPI 5 Registro conexion
 ########################################################## 
    URL_COMISIONES_REGISTRO:str = "http://localhost:5234/payment-execution-s/v1.0/service-fees/internal-transfers/register"  

    #BIANAPI 5 Actulizar conexion
 ########################################################## 
    URL_COMISIONES_ACTUALIZAR:str = "http://localhost:5234/payment-execution-s/v1.0/service-fees/internal-transfers/{CommissionCode}/update"  

      #BIANAPI 6 Listar conexion
 ########################################################## 
    URL_COMISIONES_LISTAR:str = "http://localhost:5234/payment-execution-s/v1.0/service-fees/internal-transfers/retrieve" 
    
    URI_BASE: str = os.environ.get("URI_BASE")