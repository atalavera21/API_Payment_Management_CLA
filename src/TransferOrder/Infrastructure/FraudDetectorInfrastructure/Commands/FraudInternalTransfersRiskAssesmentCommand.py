from typing import Optional
from TransferOrder.Domain.Entity.Device.DeviceEntity import DeviceEntity
from TransferOrder.Domain.Entity.PaymentOrderProcedure.CreateProcedureInternalTransfersRequestEntity import CreateProcedureInternalTransfersRequestEntity
from Core.Domain.Entities.ApiResponses.BaseResponseEntity import BaseResponseEntity, BianErrorResponseEntity
from Core.Application.Interfaces.IHttpClientApplication import IHttpClientApplication
from Core.Domain.Commons.DependencyContainer import get_dependency
from Core.Domain.Entities.HttpResponseEntity import HttpResponseEntity
from TransferOrder.Domain.Interfaces.IPaymentOrderProcedureInternalTransfersRiskAssesment import IPaymentOrderProcedureInternalTransfersRiskAssesment

from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Collections.FraudTransactionCollection import ChannelCollection, CurrencyDetailsCollection, DeviceCollection, EvaluateOperationReviewTransactionCollection, FraudTransactionCollection, DeviceTypeInfoCollection, GeolocationAddressDetailsCollection, PartyCollection, TransactionAmountCollection, TransactionCollection, NaturalPersonCollection, ContactCollection, PersonNameCollection
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.FraudDetectorSetting import FraudDetectorSetting
from datetime import datetime, timezone
from TransferOrder.Infrastructure.FraudDetectorInfrastructure.Auth.AuthCognito import AuthCognito

class FraudInternalTransfersRiskAssesmentCommand(IPaymentOrderProcedureInternalTransfersRiskAssesment):
    def __init__(self):
        self.__http_client: IHttpClientApplication = get_dependency(IHttpClientApplication)

    async def evaluate_risk(self, channel_identification: str, message_identification: str, request_body: CreateProcedureInternalTransfersRequestEntity, device: DeviceEntity) -> None:
        
        token = await AuthCognito().get_token()
        
        fraud_url = FraudDetectorSetting.FRAUD_DETECTOR_RESOURCE_URL.value
        # fraud_token = FraudDetectorSetting.FRAUD_DETECTOR_TOKEN.value
        fraud_token = token

        if fraud_url == 'None' or fraud_token == 'None':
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
        
        try:
            now_utc = datetime.now(timezone.utc)
            body_request = FraudTransactionCollection(
                EvaluateOperationReviewTransaction = EvaluateOperationReviewTransactionCollection(
                    Transaction=TransactionCollection(
                        TransactionId=str(message_identification),
                        TransactionType="FUNDS_TRANSFER_INTERN",
                        TransactionAmount=TransactionAmountCollection(
                            AmountValue=request_body.CreateProcedureInternalTransfers.PaymentTransactionAmount,
                            CurrencyDetails= CurrencyDetailsCollection(
                                CurrencyInternalIdentifier= int(request_body.CreateProcedureInternalTransfers.Payer.CurrencyDetails.CurrencyInternalIdentifier),
                                CurrencyName= ( "SOLES" if request_body.CreateProcedureInternalTransfers.Payer.CurrencyDetails.CurrencyInternalIdentifier == 1 else "DOLARES"),
                                Currency=( "PEN" if request_body.CreateProcedureInternalTransfers.Payer.CurrencyDetails.CurrencyInternalIdentifier == 1 else "USD")
                            )
                        ),
                        TransactionDateTime=now_utc.isoformat(timespec='milliseconds').replace('+00:00', 'Z'),
                        TransactionStatus="PENDING",
                        TransactionPurpose="PROPOSITO",
                        TransactionModality="INMEDIATA"
                    ),
                    InitiatingParty=PartyCollection(
                        PartyId=str(request_body.CreateProcedureInternalTransfers.AccountHolders[0].CustomerIdentificationNumber),
                        AccountId=str(request_body.CreateProcedureInternalTransfers.Payer.AccountDetails.AccountIdentification),
                        AccountNumber=str(request_body.CreateProcedureInternalTransfers.Payer.AccountDetails.AccountIdentification),
                        AccountType="CUENTA DESCONOCIDA"
                    ),
                    CounterParty=PartyCollection(
                        AccountId=str(request_body.CreateProcedureInternalTransfers.Payee.AccountDetails.AccountIdentification),
                        AccountNumber=str(request_body.CreateProcedureInternalTransfers.Payee.AccountDetails.AccountIdentification),
                        AccountType="CUENTA DESCONOCIDA",
                        NaturalPerson=NaturalPersonCollection(
                            PersonName=PersonNameCollection(),
                            Contact=ContactCollection()
                        )
                    ),
                    Channel=ChannelCollection(
                        ChannelType="MOBILE_APP",
                        ChannelCode=int(channel_identification),
                        ChannelIdentifier=str(channel_identification),
                        ApplicationVersion=str("1.1.1")
                    ),
                    Device = DeviceCollection(
                        DeviceIdentifier=(device.DeviceIdentifier if device else None),
                        Type=DeviceTypeInfoCollection(TypeIdentifier=(device.DeviceType.TypeIdentifier if device and device.DeviceType else 0)),
                        GeolocationAddressDetails=GeolocationAddressDetailsCollection(
                            LatitudeAddress=(device.Geolocation.LatitudeAddress if device and device.Geolocation else None),
                            LongitudeAddress=(device.Geolocation.LongitudeAddress if device and device.Geolocation else None)
                        ),
                        DeviceAddress=(device.DeviceAddress if device else None)
                    )
                )
            )

            self.__http_client.http(fraud_url).endpoint(
                "fraud-diagnosis-s/v1/operation-review/transactions/evaluate"
            ).headers({
                "Authorization": f"Bearer {fraud_token}",
                "channelIdentification": channel_identification,
                "messageIdentification": message_identification,
                "userIdentity": str(request_body.CreateProcedureInternalTransfers.AccountHolders[0].CustomerIdentificationNumber)
            })

            body_dict = body_request.model_dump(exclude_none=True)
            result: Optional[HttpResponseEntity] = None
            try:
                result = await self.__http_client.post(body=body_dict)   
            except Exception as e:
                return BaseResponseEntity(
                    statusCode=500,
                    data={"fraud_evaluation": "SKIPPED", "reason": str(e)},
                    errors=None
                )
            return BaseResponseEntity(
                statusCode=result.StatusCode,
                data=result.Content if result.StatusCode == 200 else None,
                errors=[
                    BianErrorResponseEntity(**err) if isinstance(err, dict)
                    else BianErrorResponseEntity(status_code=str(result.StatusCode), message=str(err))
                    for err in (result.Content.get("errors", []) if isinstance(result.Content, dict) else [])
                ] if result.StatusCode != 200 else None
            )

        except Exception as e:
            return BaseResponseEntity(
                statusCode=500,  # importante: mantener flujo sin romper
                data={"fraud_evaluation": "SKIPPED", "reason": str(e)},
                errors=None
            )