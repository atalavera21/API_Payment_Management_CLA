from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import CreateInternalTransfersRequestAdapter
from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersRiskAssesment import IPaymentOrderProcedureInternalTransfersRiskAssesment

from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Collections.FraudTransactionCollection import ClienteDestinoCollection, ClienteOrigenCollection, FraudTransactionCollection, UbicacionCollection
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.FraudDetectorSetting import FraudDetectorSetting
from datetime import datetime, timezone

class FraudInternalTransfersRiskAssesmentCommand(IPaymentOrderProcedureInternalTransfersRiskAssesment):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)

    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity, request_internal: CreateInternalTransfersRequestAdapter) -> None:
        fraud_url = FraudDetectorSetting.FRAUD_DETECTOR_URL.value
        fraud_token = FraudDetectorSetting.FRAUD_DETECTOR_TOKEN.value

        if fraud_url == 'None' or not fraud_token == 'None':
            error_message = "Faltan variables de entorno requeridas para fraude"
            return BaseResponseEntity(
                statusCode=500,
                data=None,
                errors=[
                    BianErrorResponseEntity(
                        status_code="500",
                        message=error_message
                    )
                ]
            )
        
        now_utc = datetime.now(timezone.utc)
        body_request = FraudTransactionCollection(
            idTransaction = request_body.CreateProcedureInternalTransfers.PartyReference.Identification,
            idMoneda = request_body.CreateProcedureInternalTransfers.Payer.CurrencyDetails.CurrencyInternalIdentifier,
            idCanal=channel_identification,
            cTipoTransaccion="Transferencia Interna",
            cModalidadTransaccion="APP",
            cEstadoTransaccion="PENDIENTE",
            dFechaHora= now_utc.isoformat(timespec='milliseconds').replace('+00:00', 'Z'),
            nMonto=request_body.CreateProcedureInternalTransfers.PaymentTransactionAmount,
            cMetodoCargaRetiro= "Transferencia Interna",
            cDispositivoId= (request_internal.CreateInternalTransfers.Device.Identity if request_internal.CreateInternalTransfers.Device and hasattr(request_internal.CreateInternalTransfers.Device, 'Identity') else ""),
            cIP=(request_internal.CreateInternalTransfers.Device.IpAddress if request_internal.CreateInternalTransfers.Device and hasattr(request_internal.CreateInternalTransfers.Device, 'IpAddress') else ""),
            ClienteOrigen= ClienteOrigenCollection(
                idCliente=request_body.CreateProcedureInternalTransfers.AccountHolders[0].CustomerIdentificationNumber,
                idCuenta=request_body.CreateProcedureInternalTransfers.Payer.AccountDetails.AccountIdentification,
                idTipoCuenta=1,
                cNumeroCuenta=str(request_body.CreateProcedureInternalTransfers.Payer.AccountDetails.AccountIdentification),
            ),
            ClienteDestino=ClienteDestinoCollection(
                idCliente=1,
                idCuenta=request_body.CreateProcedureInternalTransfers.Payee.AccountDetails.AccountIdentification,
                idTipoCuenta=1,
                cNombreCompleto="NOMBRE CLIENTE",
                cTelefono=""
            ),
            Ubicacion=UbicacionCollection(
                cUbicacion=(request_internal.CreateInternalTransfers.Device.Ubication if request_internal.CreateInternalTransfers.Device and hasattr(request_internal.CreateInternalTransfers.Device, 'Ubication') else ""),
                cGeolocalizacionLatitud=(request_internal.CreateInternalTransfers.Device.GeolocationLatitude if request_internal.CreateInternalTransfers.Device and hasattr(request_internal.CreateInternalTransfers.Device, 'GeolocationLatitude') else ""),
                cGeolocalizacionLongitud=(request_internal.CreateInternalTransfers.Device.GeolocationLongitude if request_internal.CreateInternalTransfers.Device and hasattr(request_internal.CreateInternalTransfers.Device, 'GeolocationLongitude') else "")
            )
        )
        self.__http_client.http(fraud_url
            ).endpoint("fraud-detector-engine-s/v1/transaction-evaluation/evaluation"
            ).headers({
            "Authorization": f"Bearer {fraud_token}",
            "x-channel-identification": channel_identification,
            "x-message-identification": message_identification,
            "x-user-identity": str(request_body.CreateProcedureInternalTransfers.AccountHolders[0].CustomerIdentificationNumber)
            })
        
        body_dict = body_request.model_dump(exclude_none=True)
        result: HttpResponseEntity = await self.__http_client.post(body=body_dict)

        return BaseResponseEntity(
            statusCode=result.StatusCode,
            data=result.Content if result.StatusCode == 200 else None,
            errors=[
                BianErrorResponseEntity(**err) if isinstance(err, dict)
                else BianErrorResponseEntity(status_code=str(result.StatusCode), message=str(err))
                for err in (result.Content.get("errors", []) if isinstance(result.Content, dict) else [])
            ] if result.StatusCode != 200 else None
        )
        