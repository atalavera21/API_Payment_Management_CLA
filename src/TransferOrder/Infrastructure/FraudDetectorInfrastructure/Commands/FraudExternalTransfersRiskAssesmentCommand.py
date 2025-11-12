from typing import Any, Dict
from TransferOrder.Domain.Entity.CreateTransferOrder.CreateTransferOrderRequest import CreateTransferOrderRequest
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureExternalTransfersRiskAssesment import IPaymentOrderProcedureExternalTransfersRiskAssesment
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Collections.FraudTransactionCollection import ClienteDestinoCollection, ClienteOrigenCollection, FraudTransactionCollection, UbicacionCollection
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.FraudDetectorSetting import FraudDetectorSetting
from datetime import datetime, timezone

class FraudExternalTransfersRiskAssesmentCommand(IPaymentOrderProcedureExternalTransfersRiskAssesment):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)

    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: Dict[str, Any], request_external:CreateTransferOrderRequest, user_identity: str, id_cuenta_debtor:str) -> None:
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
    
        create_external = request_body["CreateExternalTransfers"]
        now_utc = datetime.now(timezone.utc)
        body_request = FraudTransactionCollection(
            idTransaction = request_external.CreateExternalTransfers.PartyReference.Identification,
            idMoneda = create_external["CurrencyDetails"]["CurrencyCodeIdentifier"],
            idCanal=channel_identification,
            cTipoTransaccion="Transferencia Interbancaria",
            cModalidadTransaccion="APP",
            cEstadoTransaccion="PENDIENTE",
            dFechaHora= now_utc.isoformat(timespec='milliseconds').replace('+00:00', 'Z'),
            nMonto=request_external.CreateExternalTransfers.Transaction.Amount.Value,
            cMetodoCargaRetiro= "Transferencia Interbancaria",
            cDispositivoId= (request_external.CreateExternalTransfers.Device.Identity if request_body.CreateProcedureInternalTransfers.Device and hasattr(request_body.CreateProcedureInternalTransfers.Device, 'Identity') else ""),
            cIP=(request_external.CreateExternalTransfers.Device.IpAddress if request_body.CreateProcedureInternalTransfers.Device and hasattr(request_body.CreateProcedureInternalTransfers.Device, 'IpAddress') else ""),
            ClienteOrigen= ClienteOrigenCollection(
                idCliente=int(user_identity),
                idCuenta=int(id_cuenta_debtor),
                idTipoCuenta=1,
                cNumeroCuenta=str(id_cuenta_debtor),
            ),
            ClienteDestino=ClienteDestinoCollection(
                idCliente=1,
                idCuenta=create_external["Creditor"]["Account"]["CCIIdentification"][6:-2].lstrip('0'),
                idTipoCuenta=1,
                cNombreCompleto=create_external["Creditor"]["PersonName"]["FullName"],
                cTelefono=create_external["Creditor"]["Contact"]["MobileNumber"]
            ),
            Ubicacion=UbicacionCollection(
                cUbicacion=(request_external.CreateExternalTransfers.Device.Ubication if request_external.CreateExternalTransfers.Device and hasattr(request_external.CreateExternalTransfers.Device, 'Ubication') else ""),
                cGeolocalizacionLatitud=(request_external.CreateExternalTransfers.Device.GeolocationLatitude if request_external.CreateExternalTransfers.Device and hasattr(request_external.CreateExternalTransfers.Device, 'GeolocationLatitude') else ""),
                cGeolocalizacionLongitud=(request_external.CreateExternalTransfers.Device.GeolocationLongitude if request_external.CreateExternalTransfers.Device and hasattr(request_external.CreateExternalTransfers.Device, 'GeolocationLongitude') else "")
            )
        )

        self.__http_client.http(fraud_url
            ).endpoint("fraud-detector-engine-s/v1/transaction-evaluation/evaluation"
            ).headers({
            "Authorization": f"Bearer {fraud_token}",
            "x-channel-identification": channel_identification,
            "x-message-identification": message_identification,
            "x-user-identity": str(user_identity)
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
        