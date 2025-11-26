from TransferOrder.Domain.Entity.Device.DeviceTypeEntity import DeviceTypeEntity
from TransferOrder.Domain.Entity.Device.GeolocationEntity import GeolocationEntity
from TransferOrder.Domain.Entity.Device.DeviceEntity import DeviceEntity
from TransferOrder.Application.Adapters.CreateInternalTransfersAdapter import DeviceAdapter

class DeviceMapper:

    @staticmethod
    def to_entity(input: DeviceAdapter) -> DeviceEntity:
        datos = input

        entity = DeviceEntity(
            DeviceIdentifier=getattr(datos, "DeviceIdentifier", None),
            DeviceAddress=getattr(datos, "DeviceAddress", None),
            Geolocation=(
                GeolocationEntity(
                    LatitudeAddress=getattr(
                        getattr(datos, "GeolocationAddressDetails", None),
                        "LatitudeAddress",
                        None
                    ),
                    LongitudeAddress=getattr(
                        getattr(datos, "GeolocationAddressDetails", None),
                        "LongitudeAddress",
                        None
                    )
                )
                if getattr(datos, "GeolocationAddressDetails", None)
                else None
            ),
            DeviceType=(
                DeviceTypeEntity(
                    TypeIdentifier=getattr(
                        getattr(datos, "Type", None),
                        "TypeIdentifier",
                        None
                    )
                )
                if getattr(datos, "Type", None)
                else None
            )
        )

        return entity