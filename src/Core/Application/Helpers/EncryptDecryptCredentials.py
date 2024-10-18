import sys
sys.path.append(".")
from  cryptocode import encrypt, decrypt

class EncryptDecryptCredentials:
    def __init__(self, Key:str="AAED4554C235927C03BAD5BC313E81B0FBEB6FEC5BB60E682C70A7D5C8890B20"):
        self.__key = Key
    def encriptar(self,credencial:str):
        encriptar = encrypt(credencial,self.__key)
        return encriptar
    
    def desencriptar(self,credencialE):
        desencriptar = decrypt(credencialE,self.__key)
        return desencriptar
        
