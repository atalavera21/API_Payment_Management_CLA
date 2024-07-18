from Core.Application.Adpaters.GlobalErrorAdapter import GlobalErrorAdapter
from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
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

    def EasyListErrorRespond(self, errorList: list, nStatus=400) -> ResponseAdapter:
        return ResponseAdapter(            
            status=nStatus,            
            errors=errorList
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
        
    def EasyListErrorBianRespond(self, errorList: list, nStatus=400) ->ResponseBianAdapter:
        
        responseError =  ResponseBianAdapter(
            errors=errorList,
            status=nStatus
        )
        return responseError
        return responseError.dict(exclude_unset=True)