from Comisiones.Application.ComisionesApplicationSetting import ComisionesApplicationSetting 
from Comisiones.Presentation.ComisionesController import ComisionesController 

from Commission.Application.CommissionApplicationSetting import CommissionApplicationSetting
from Commission.Presentation.CommissionController import CommissionController

from TransferOrder.Application.TransferOrderApplicationSetting import TransferOrderApplicationSetting
from TransferOrder.Presentation.PaymentOrderProcedureController import PaymentOrderProcedureController
from TransferOrder.Presentation.TransferOrderController import TransferOrderController
from TransferOrder.Presentation.ContactSweepController import ContactSweepController
from TransferOrder.Presentation.InternalTransfersController import InternalTransfersController

from Core.Application.Adpaters.ResponseAdapter import ResponseAdapter
from Core.Application.CoreApplicationSetting import CoreApplicationSetting
from Core.Application.Helpers.EasyResponseHelper import EasyResponseHelper

from CronJob.Application.CronJobApplicationSetting import CronJobApplicationSetting
from CronJob.Application.Interfaces import ICronJobApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from contextlib import asynccontextmanager

from fastapi import FastAPI, Query
import uvicorn

EasyResponse = EasyResponseHelper()
#Add Core Services
CoreApplicationSetting()

app = FastAPI(docs_url="/docs/openapi", redoc_url="/docs/reopenapi")
app.title = "Microintegrator-Small-ERP"
app.version = "1.0"

#Add CronJob
CronJobApplicationSetting()
@asynccontextmanager
async def lifespan(app: FastAPI):
    cronJob: ICronJobApplication = get_dependency(ICronJobApplication)
    await cronJob.add_loop_jobs()
    yield

app.router.lifespan_context = lifespan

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
app.include_router(ContactSweepController, prefix=context_path)
app.include_router(PaymentOrderProcedureController, prefix=context_path)
app.include_router(InternalTransfersController, prefix=context_path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")