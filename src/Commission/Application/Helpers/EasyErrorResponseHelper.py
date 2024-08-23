from Commission.Application.Adapters.ErrorResponseAdapter import ErrorResponseAdapter
from Core.Domain.Enums.InternalHttpMenssage import InternalHttpMenssage

class EasyErrorResponseHelper:
    def EasyListErrorRespond(self, errorList: list, cMessage: str = None) -> ErrorResponseAdapter:
            return ErrorResponseAdapter(
                success=0,
                message=InternalHttpMenssage.RequestError if cMessage == None else cMessage,
                errors=errorList,
                status=400
            )