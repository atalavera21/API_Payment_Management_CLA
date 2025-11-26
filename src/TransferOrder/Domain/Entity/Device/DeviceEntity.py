from pydantic import BaseModel
from typing import Optional
from TransferOrder.Domain.Entity.Device.DeviceTypeEntity import DeviceTypeEntity
from TransferOrder.Domain.Entity.Device.GeolocationEntity import GeolocationEntity

class DeviceEntity(BaseModel):
    DeviceIdentifier: Optional[str] = None
    DeviceType: Optional[DeviceTypeEntity] = None
    Geolocation: Optional[GeolocationEntity] = None
    DeviceAddress: Optional[str] = None