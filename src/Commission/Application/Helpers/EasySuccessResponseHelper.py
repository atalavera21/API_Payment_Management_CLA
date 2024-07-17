from Commission.Application.Adapters.ExternalResponseAdapter import ExternalResponseAdapter
from Commission.Application.Adapters.RegisterExternalTransfersResponse import RegisterExternalTransfersResponse
from Commission.Application.Adapters.UpdateExternalTransfersResponse import UpdateExternalTransfersResponse
from Commission.Application.Adapters.RetrieveExternalTransfersResponse import RetrieveExternalTransfersResponse
from Core.Domain.Enums.InternalHttpMenssage import InternalHttpMenssage

class EasySuccessResponseHelper:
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