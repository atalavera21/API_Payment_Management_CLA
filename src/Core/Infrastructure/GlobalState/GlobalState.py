from typing import Any, Dict, Optional

class GlobalState:
    __instance = None
    __dictionary: Dict[str, Any] = {}
    
    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(GlobalState, cls).__new__(cls)
        return cls.__instance
    
    def set_value(cls, clave: str, valor: Any) -> None:
        cls.__dictionary[clave] = valor

    def get_value(cls, clave: str) -> Optional[Any]:
        if clave in cls.__dictionary:
            return cls.__dictionary[clave]
        else:
            return None
    
    def delete_item(cls, clave: str) -> None:
        if clave in cls.__dictionary:
            del cls.__dictionary[clave]
        else:
            print(f"La clave '{clave}' no existe.")
    
    def exist_item(cls, clave: str) -> bool:
        return clave in cls.__dictionary

GlobalStates = GlobalState()