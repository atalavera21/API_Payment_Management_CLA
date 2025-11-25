from TransferOrder.Domain.Entity.Device.DeviceTypeEntity import DeviceTypeEntity
from TransferOrder.Domain.Entity.Device.GeolocationEntity import GeolocationEntity
from TransferOrder.Domain.Entity.Device.DeviceEntity import DeviceEntity
from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import DeviceAdapter

class DeviceMapper:

    @staticmethod
    def to_entity(input: DeviceAdapter) -> DeviceEntity:
        datos = input

        entity = DeviceEntity(
            DeviceIdentifier=datos.DeviceIdentifier,
            DeviceAddress=datos.DeviceAddress,
            Geolocation=GeolocationEntity(
                LatitudeAddress= datos.GeolocationAddressDetails.LatitudeAddress,
                LongitudeAddress=datos.GeolocationAddressDetails.LongitudeAddress
            ),
            DeviceType=DeviceTypeEntity(
                TypeIdentifier=(
                    datos.Type.TypeIdentifier
                    if datos.Type else None
                )
            )
        )

        return entity