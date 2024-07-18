from typing import Any, Type, TypeVar
from Core.Domain.Entities import BianErrorResponseEntity
from Core.Application.Adpaters.ResponseBianAdapter import ResponseBianAdapter

# ********************************************************************************************************          
# * Copyright © 2024 Caja Los Andes- All rights reserved.   
# * 
# * Info                  : Easy Response para Apis de negocio
# *
# * By                    : Victor Jhampier Caxi Maquera
# * Email/Mobile/Phone    : victorjhampier@gmail.com | 968991*14
# *
# * Creation date         : 20/06/2024
# * 
# **********************************************************************************************************

T = TypeVar('T', bound=ResponseBianAdapter)
class EasyBianResponseHelper:

    def easy_error_respond(self, cErrorCode: str, cErrorMessage: str, nStatus=500) -> ResponseBianAdapter:
        objErrors:BianErrorResponseEntity = BianErrorResponseEntity(
            status_code=cErrorCode,
            message=cErrorMessage
        )
        return ResponseBianAdapter(            
            statusCode=nStatus,            
            errors=[objErrors]
        )

    def easy_general_error_respond(self, _T: Type[T], errorList: list[BianErrorResponseEntity], nStatus=400) -> T:
        # return ResponseBianAdapter(            
        #     status=nStatus,            
        #     errors=errorList
        # )
        return _T(
            statusCode=nStatus,            
            errors=errorList
        )

    def easy_empty_respond(self, _T: Type[T], nStatus=204) -> T:
        # return ResponseBianAdapter(            
        #     status=204
        # )
        return _T(
            statusCode=nStatus
        )

    def easy_success_respond(self, _T: Type[T], data_response: Any) -> T:
        result = _T(
            statusCode=200
        )
        for prop in _T.__annotations__.keys():
            if prop not in ["statusCode", "errors"]:                
                setattr(result, prop, data_response)
                break
        return result