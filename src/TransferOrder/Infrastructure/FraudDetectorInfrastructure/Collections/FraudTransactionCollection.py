from pydantic import BaseModel
from typing import Optional

class ClienteOrigenCollection(BaseModel):
    idCliente: int = 0
    idCuenta: int = 0
    idTipoCuenta: int = 0
    cNumeroCuenta: str = "string"

class ClienteDestinoCollection(BaseModel):
    idCliente: int = 0
    idCuenta: int = 0
    idTipoCuenta: int = 0
    cNombreCompleto: str = "string"
    cTelefono: str = "string"

class UbicacionCollection(BaseModel):
    cUbicacion: str = "string"
    cGeolocalizacionLatitud: str = "string"
    cGeolocalizacionLongitud: str = "string"

class FraudTransactionCollection(BaseModel):
    idTransaction: int = 0
    idMoneda: int = 0
    idCanal: int = 0
    cTipoTransaccion: str = "string"
    cModalidadTransaccion: str = "string"
    cEstadoTransaccion: str = "string"
    dFechaHora: str = "string"
    nMonto: float = 0
    cMetodoCargaRetiro: str = "string"
    cDispositivoId: str = "string"
    cIP: str = "string"
    ClienteOrigen: ClienteOrigenCollection
    ClienteDestino: ClienteDestinoCollection
    Ubicacion: UbicacionCollection

