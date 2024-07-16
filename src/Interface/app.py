from Comisiones.Application.ComisionesApplicationSetting import ComisionesApplicationSetting 
#from Client.Presentation.ClientController import ClientController 
from Comisiones.Presentation.ComisionesController import ComisionesController 

from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Commission.Application.CommissionApplicationSetting import CommissionApplicationSetting
from Commission.Presentation.CommissionController import CommissionController

from TransferOrder.Presentation.TransferOrderController import TransferOrderController
from TransferOrder.Application.TransferOrderApplicationSetting import TransferOrderApplicationSetting

from ContactSweep.Application.ContactSweepApplicationSetting import ContactSweepApplicationSetting
from ContactSweep.Presentation.ContactSweepController import ContactSweepController

from Core.Application.Adpaters.Calcular.ResponseAdapter import ResponseAdapter
from Core.Application.CoreApplicationSetting import CoreApplicationSetting
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper

import os
from fastapi import FastAPI, Query
import uvicorn

EasyResponse = EasyResponseHelper()
#Add Core Services
CoreApplicationSetting()

app = FastAPI(docs_url="/docs/openapi", redoc_url="/docs/reopenapi")
app.title = "Microintegrator-Small-ERP"
app.version = "1.0"

context_path = "/payment-management-b/v1"

@app.get("/", response_model=ResponseAdapter)
def default():
    return EasyResponse.EasySuccessRespond( {"Info":"Victor Caxi All rights reserved" })

# Add Client App and Services
ComisionesApplicationSetting()
app.include_router(ComisionesController, prefix=context_path) 

CommissionApplicationSetting()
app.include_router(CommissionController, prefix=context_path)

TransferOrderApplicationSetting()
app.include_router(TransferOrderController, prefix=context_path)

ContactSweepApplicationSetting()
app.include_router(ContactSweepController, prefix=context_path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")