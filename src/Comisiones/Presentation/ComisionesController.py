from Comisiones.Domain.Entity.Calcular.CalcularQueryDataEntity import CalculateCommissionIndentifierAdapter  
from Comisiones.Application.Interfaces.IComisionQueryCaseApplication import IComisionesQueryCaseApplication 
from Comisiones.Domain.Entity.Registrar.RegistrarQueryDataEntity import RequestBody 
from Comisiones.Application.Interfaces.IComisionQueryCaseApplication import IComisionesQueryCaseApplication 
from Comisiones.Domain.Entity.Listar.ListarQueryDataEntity import CommisionIdentifierAdapter  
from Comisiones.Domain.Entity.Actualizar.ActualizarQueryDataEntity import REQUEST_UpdateServiceFeesInternalTransfers


from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper
from Core.Domain.Commons.DependencyContainer import get_dependency
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import Query, Header, Body, Depends, Response
import traceback
import logging 
from typing import Optional
  
EasyResponse = EasyResponseHelper()
ComisionesController = APIRouter(tags=["BQ - InternalTransfers"])

Logger = logging.getLogger(__name__)
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s'))
Logger.addHandler(console_handler)


 #BIANAPI 4 Calcular
 ##########################################################
# Endpoint de FastAPI  
@ComisionesController.post("/internal-transfers/execute")
async def execute_service_fees_internal_transfers(
    channelIdentification: str = Header(...),
    messageIdentification: str = Header(...),
    customerIndicator: bool = Query(None),
    customerIdentificationNumber: int = Query(None),
    request: CalculateCommissionIndentifierAdapter = Body(...)):
    try:
        comisionesQuery:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryCaseApplication)
        responseApp = await comisionesQuery.post_comision_calcular(channelIdentification, messageIdentification, customerIndicator, customerIdentificationNumber, request)
        
        if responseApp.statusCode == 204:
            return Response(status_code=responseApp.statusCode)
        
        return JSONResponse(
            status_code=responseApp.statusCode,
            content=jsonable_encoder(responseApp, exclude_none=True)
        )

    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("500","Ocurrió el siguiente error: "+ str(ex)), exclude_none=True)
        ) 
    
     
     
 ##########################################################

  #BIANAPI 5 REGISTRAR
 ##########################################################

@ComisionesController.post("/internal-transfers/register")
async def post_registrar_comisiones_de_transferencias_internas(
    channelIdentification: str = Header(...),
    messageIdentification: str = Header(...),
    request: RequestBody = Body(...)
    ):
    try:
        comisionesQuery:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryCaseApplication)
        responseApp= await comisionesQuery.post_comision_registar(channelIdentification, messageIdentification, request)
        return JSONResponse(
            status_code=responseApp.status,
            content=jsonable_encoder(responseApp.data)
        )
    except Exception as ex:
        track = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content={"code": "500", "message": f"Ocurrió el siguiente error: {str(ex)}"}
        )
###################################################### 



#BIANAPI 5 Actualizar
 ##########################################################
@ComisionesController.patch("/internal-transfers/update")
async def patch_actualizar_comisión_para_transferencias_internas(
    channelIdentification: str = Header(...),
    messageIdentification: str = Header(...),
    CommissionCode : int = Query(...),
    _body: REQUEST_UpdateServiceFeesInternalTransfers = Body(...)
):
    try:
        comisionesQuery:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryCaseApplication)
        responseApp = await comisionesQuery.patch_comision_actualizar(channelIdentification, messageIdentification, commission_cod=CommissionCode, body=_body)
        return JSONResponse(
            status_code=responseApp.status,
            content=jsonable_encoder(responseApp.data)
        )
    except Exception as ex:
        track = traceback.format_exc()
        # Suponiendo que tienes un logger configurado, lo usarías así:
        Logger.error(track.replace('\n', ' ').strip())
        error_response = {
            "status_code": "500",
            "status": "Internal Server Error",
            "message": f"Ocurrió el siguiente error: {str(ex)}"
        }
        return JSONResponse(status_code=500, content=error_response) 
    


    #BIANAPI 6 LISTAR
 ########################################################## 
def get_commision_identifier_adapter(
    AdditionalProductCode: int = Query(..., description="Código adicional del producto"),
    ProductChannelReference: Optional[int] = Query(None, description="Referencia del canal del producto"),
    TransactionChannelReference: int = Query(..., description="Referencia del canal de la transacción"),
    AccountTypeIdentifier: int = Query(..., description="Referencia al tipo de cuenta"),
    PersonTypeIdentifier: int = Query(..., description="Referencia al tipo de persona"),
    CurrencyInternalIdentifier: int = Query(..., description="Referencia a la Moneda"),
    ComissionType: int = Query(..., description="Tipo de comisión"),
    InterplazaIndicator: Optional[bool] = Query(None, description="Indicador de interplaza")
) -> CommisionIdentifierAdapter:
    return CommisionIdentifierAdapter(
        AdditionalProductCode=AdditionalProductCode,
        ProductChannelReference=ProductChannelReference,
        TransactionChannelReference=TransactionChannelReference,
        AccountTypeIdentifier=AccountTypeIdentifier,
        PersonTypeIdentifier=PersonTypeIdentifier,
        CurrencyInternalIdentifier=CurrencyInternalIdentifier,
        ComissionType=ComissionType,
        InterplazaIndicator=InterplazaIndicator
    )
@ComisionesController.get("/internal-transfers/retrieve")
async def Listar_comisión_para_transferencias_internas_en_cuentas_digitales(
    channelIdentification: str = Header(...),
    messageIdentification: str = Header(...),
    input: CommisionIdentifierAdapter = Depends(get_commision_identifier_adapter)
): 
    try:
        comisionesQuery:IComisionesQueryCaseApplication = get_dependency(IComisionesQueryCaseApplication)
        
        responseApp= await comisionesQuery.get_comision_listar(channelIdentification, messageIdentification, input)

        return JSONResponse(
            status_code=responseApp.status,
            content=jsonable_encoder(responseApp.data)
        )

    except Exception as ex:
        track:str = traceback.format_exc()
        Logger.error(track.replace('\n',' ').strip())
        return JSONResponse(
            status_code=500,
            content=jsonable_encoder(EasyResponse.EasyErrorRespond("500","Ocurrió el siguiente error: "+ str(ex)))
        )
  