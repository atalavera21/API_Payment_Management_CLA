class MessageException:
    codigo_errores = {
        4001: "El ## ya está registrado.",
        4002: "El ## ya se está utilizando.",
        4003: "Registro solo para clientes.",
        4004: "## está incompleta.",
        4005: "No sigue el procedimiento.",
        4006: "Has excedido el límite de intentos, inténtalo mañana.",
        4007: "Validación facial fallida.",
        4008: "El ## no corresponde a la solicitud.",
        4009: "En este momento no podemos atenderte.",
        4010: "La cuenta ha sido bloqueada por múltiples intentos.",
        4011: "## es requerido.",
        4012: "Token Digital Inactivo.",
        4013: "Cliente no registrado.",
        4096: "No autoriza el tratamiento de datos.",
        4097: "Parámetros incorrectos.",
        4098: "Error general interno.",
        
        6001: "Datos del cliente ## no encontrados.",
        6002: "Ingrese un tipo de persona válido.",
        6003: "Ingrese un tipo de modalidad válido.",
        6004: "Tipo de documento no válido.",
        
        6005: "No se encontró una consulta previa válida.",
        6006: "Error al consultar datos de consulta de transferencia.",
        6007: "Numero de CCI no corresponde al deudor.",
        6008: "La modalidad Interoperabilidad no admite la moneda dólar.",
        6009: "Debe enviar un tipo de persona válido.",
        6010: "Modalidad no permitida.",
        6011: "Identificador de moneda fuera de rango.",
        6012: "Error al consultar datos de comisiones.",
        6013: "Tarifa de CCE no encontrada.",
        6014: "El monto total a transferir es incorrecto.",
        6015: "El monto de la comisión es incorrecto.",
        6016: "Traza de consulta inválida, debe contener valores hexadecimales.",
        6017: "Error al crear la orden de transferencia.",
        6018: "Hubo un error en la cuenta origen (##)",
        6019: "Hubo un error en la cuenta destino (##)",
        6020: "Operación bloqueada por detección de fraude."
    }
    
    @classmethod
    def getErrorByCode(cls, code: int, Replace: str = ""):
        result = cls.codigo_errores.get(code, "")
        if result:
            return result.replace("##", Replace)
        return "Error desconocido."