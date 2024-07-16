from Core.Application.Adpaters.Calcular.GlobalErrorAdapter import ErrorModel, GlobalErrorAdapter
from Core.Application.Adpaters.Calcular.ResponseAdapter import ResponseAdapter 

from Core.Application.Adpaters.Registrar.GlobalErrorAdapter import ErrorModel, GlobalErrorAdapter
from Core.Application.Adpaters.Registrar.ResponseAdapter import ResponseAdapter  

from Core.Application.Adpaters.Actualizar.GlobalErrorAdapter import ErrorModel, GlobalErrorAdapter
from Core.Application.Adpaters.Actualizar.ResponseAdapter import ResponseAdapter  

from Core.Application.Adpaters.ComisionesCCE.ErrorResponseAdapter import ErrorResponseAdapter
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter as SuccessRespond

from Core.Application.Adpaters.Listar.GlobalErrorAdapter import ErrorModel, GlobalErrorAdapter
from Core.Application.Adpaters.Listar.ResponseAdapter import ResponseAdapter 

from Core.Application.Adpaters.ExternalExecute.ExternalResponseAdapter import ExternalResponseAdapter

from Core.Application.Adpaters.ExternalExecute.RegisterResponseAdapter import RegisterExternalTransfersResponse 
from Core.Application.Adpaters.ExternalExecute.UpdateResponseAdapter import UpdateExternalTransfersResponse 
from Core.Application.Adpaters.ExternalExecute.RetrieveResponseAdapter import RetrieveExternalTransfersResponse 

from Core.Application.Adpaters.ResponseBianAdapter import ResponseBianAdapter 

from Core.Domain.Enums.InternalHttpMenssage import InternalHttpMenssage

class EasyResponseHelper:

    def EasyErrorRespond(self, cErrorCode: str, cErrorMessage: str, nStatus=500) -> ResponseAdapter:
        objErrors:GlobalErrorAdapter = GlobalErrorAdapter(
            code=cErrorCode,
            message=cErrorMessage
        )        
        return ResponseAdapter(            
            status=nStatus,            
            errors=[objErrors]
        )
        arrErrorMessage = [objErrors]
        return GlobalErrorAdapter(
           error=arrErrorMessage
        )

    def EasyListErrorRespond(self, errorList: list, cMessage: str = None) -> ErrorResponseAdapter:
        return ErrorResponseAdapter(
            success=0,
            message=InternalHttpMenssage.RequestError if cMessage == None else cMessage,
            errors=errorList,
            status=400
        )

    def EasyEmptyRespond(self) -> ResponseAdapter:
        return ResponseAdapter(            
            status=204
            # message=InternalHttpMenssage.SuccessEmpty if cMessage == None else cMessage
        )

    def EasySuccessRespond(self, dataResponse) -> ResponseAdapter:
        return ResponseAdapter(
            status=200,  
            # message= InternalHttpMenssage.Success if cMessage == None else cMessage,
            data=dataResponse
        )

    def EasySuccessExternalRespond(self, dataResponse, successType:str, nSuccess: int = 1, cMessage: str = None):

        if successType == "execute":
            return ExternalResponseAdapter (
                success=nSuccess,
                message= InternalHttpMenssage.Success if cMessage == None else cMessage,
                ExecuteExternalTransfersResponse=dataResponse,
                status=200
            )
        
        if successType == "register":
            return RegisterExternalTransfersResponse (
                success=nSuccess,
                message= InternalHttpMenssage.Success if cMessage == None else cMessage,
                RegisterExternalTransfersResponse=dataResponse,
                status=200
            )
        if successType == "update":
            return UpdateExternalTransfersResponse (
                success=nSuccess,
                message= InternalHttpMenssage.Success if cMessage == None else cMessage,
                UpdateExternalTransfersResponse=dataResponse,
                status=200
            )
        if successType == "retrieve":
            return RetrieveExternalTransfersResponse (
                success=nSuccess,
                message= InternalHttpMenssage.Success if cMessage == None else cMessage,
                RetrieveExternalTransfersResponse=dataResponse,
                status=200
            )

    def EasyBianErrorRespond(self, cStatusCode: str, cMessage:str) -> ResponseBianAdapter:
        return ResponseBianAdapter(
            status_code=cStatusCode,
            status="WARNING",
            message=cMessage
        )
